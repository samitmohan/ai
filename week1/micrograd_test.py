import random

import matplotlib.pyplot as plt
import numpy as np

# writing micrograd from scratch (first attempt lol)
'''
Goal:
- first i need to build a value class which has ops, backward, _prev and toposort
- second i need to build neuron, layer, mlp and module for zero_grad and params
- then create random weights, biases, run the network (like a mini training loop) and see how loss goes down and make a graph of it
'''

class Value:
    def __init__(self, data, _children=()):
        self.data = data
        self.grad = 0
        self._backward = lambda: None # backward function we'll call later
        self._prev = set(_children) # children for topological sort

    def __repr__(self):
        return f"Value is {self.data}, grad is {self.grad}"

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other) # Value(2) + 2. (2 + Value(2) goes to __radd__)
        out = Value(self.data + other.data, (self, other))
        # also compute backward pass for this (_backward is a closure: it remembers self, other, out)
        def _backward():
            self.grad += 1 * out.grad # we do * out.grad which is the global derivative
            other.grad += 1 * out.grad
        out._backward =  _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other) # this is a safer way to write it.
        out = Value(self.data * other.data, (self, other))

        def _backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = _backward
        return out

    def __pow__(self, other):
        assert isinstance(other, (int, float)) # exponent is a constant, no grad for it
        out = Value(self.data**other, (self,))
        def _backward():
            # derivative of a^b wrt a = b * a**(b-1)
            self.grad += other * self.data**(other-1) * out.grad
        out._backward =  _backward
        return out

    def relu(self):
        out = Value(max(self.data, 0), (self, ))
        def _backward():
            # relu derivative depends on value of out...
            self.grad += (out.data > 0) * out.grad
        out._backward = _backward
        return out

    def __radd__(self, other): # 0 + Value, sum() starts at 0
        return self + other

    def __neg__(self): # -Value
        return self * -1

    def __sub__(self, other): # Value - Value, Value - 2
        return self + (-other)

    # i am not writing log, __rsub__ or __rmul__ or __rdiv__. r ops only fire when the left side is not a Value (2 - Value needs __rsub__, Value - 2 needs __sub__)
    # i was calling this outside backward() : big mistake. i should only call topo after i know which node has ended (and that will be made in backward())
    '''
    Note: there are two methods to write topo: kahn (indeg0) and dfs post order(micrograd)
    For micrograd, DFS. It needs no degree bookkeeping, and the graph is small.
    '''
    def backward(self):
        # we need a way to walk backward through computation graph and calculate gradients wrt each parameter on Loss.
        answer = []
        visited = set()
        def build_topo(root):
            if root not in visited: # set lookup is O(1), list lookup scans the whole list
                visited.add(root) # mark seen
                for child in root._prev:
                    build_topo(child) # build for child
                answer.append(root) # root goes after all its children (post order)
        build_topo(self)
        self.grad = 1 # initialised (all are 0 at start)
        for vertex in reversed(answer):
            vertex._backward()


# Engine is over, time to write Neuron.
# Neuron consists of Module (zero_grad, params), neuron, layer, mlp 

class Module:
    def zero_grad(self):
        for p in self.parameters():
            p.grad = 0

    def parameters(self):
        return []

class Neuron(Module):
    # one neuron has weights and biases
    def __init__(self, number_of_inputs, nonlin=True):
        self.weights = [Value(random.uniform(-1, 1)) for _ in range(number_of_inputs)]
        self.bias = Value(random.uniform(-1, 1))
        self.nonlin = nonlin

    def __call__(self, x):
        act = sum(wi*xi for wi, xi in zip(self.weights, x)) + self.bias
        return act.relu() if self.nonlin else act

    def parameters(self):
        return self.weights + [self.bias]

class Layer(Module):
    # a layer has multiple neurons
    def __init__(self, number_of_input, number_of_output, nonlin=True):
        self.neurons = [Neuron(number_of_input, nonlin) for _ in range(number_of_output)]

    def __call__(self, x):
        out = [neuron(x) for neuron in self.neurons]
        return out

    def parameters(self):
        params=[]
        for neuron in self.neurons:
            params.extend(neuron.parameters())
        return params


class MLP(Module):
    # multiple layers
    def __init__(self, number_of_inputs, number_of_outputs):
        size = [number_of_inputs] + number_of_outputs
        # last layer stays linear (no relu) so the output can go negative
        self.layers = [Layer(size[i], size[i+1], nonlin=(i != len(size) - 2)) for i in range(len(size) - 1)]

    def __call__(self, x):
        for layer in self.layers:
            x = layer(x) # build this layer
        return x

    def parameters(self):
        return [param for layer in self.layers for param in layer.parameters()]


if __name__ == "__main__":
    # Create simple MLP, train it on a toy dataset, and visualize the loss over time.
    # toy dataset: y = 2x + 1
    X = np.linspace(-1,1,100)
    Y = 2 * X + 1

    # MLP
    mlp = MLP(1, [10, 1]) # 1 input, 10 hidden neurons, 1 output

    # training loop
    losses = []
    for epoch in range(100):
        loss = 0
        for x, y in zip(X, Y):
            inp = Value(x)
            target = Value(y)
            # forward pass
            prediction = mlp([inp])[0]  # what does this mean? it means we are passing a list of inputs to the MLP, and it returns a list of outputs. Since we have only one output neuron, we take the first element of the output list. 

            loss += (prediction - target) ** 2 # MSE loss
        loss = loss * (1 / len(X)) # average loss
        losses.append(loss.data)
        print(f"epoch {epoch:3d} | loss {loss.data:.5f}")
        mlp.zero_grad()
        loss.backward()

        for param in mlp.parameters():
            # sgd step (backward already ran above)
            param.data -= 0.1 * param.grad # update in opposite direction of gradient

    plt.plot(losses)
    plt.xlabel('Epochs')
    plt.ylabel('Loss')
    plt.title('Loss over epochs')
    plt.show()
