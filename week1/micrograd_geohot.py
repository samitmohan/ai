# this is an attempt to write micrograd like george hotz.
'''
g is the gradient arriving from above, how much loss changes if this output changes...
a.grad += b.data * out.grad 
grad of X must be (100, 1). You have g (100, 10) and w1 (1, 10). Only g @ w1.T, which is (100,10) @ (10,1), gives (100, 1).
grad of w1 must be (1, 10). You have X (100, 1) and g (100, 10). Only X.T @ g, which is (1,100) @ (100,10), gives (1, 10).
'''

import numpy as np

class Tensor:
    def __init__(self, data, _children=(), _backward=lambda _: ()): # leaf: no children, so no grads to pass down
        self.data, self.grad, self._backward, self._children = data, 0, _backward, _children
    def __add__(self, other): return Tensor(self.data + other.data, (self, other), lambda g:(g, g))
    def __sub__(self, other): return Tensor(self.data - other.data, (self, other), lambda g:(g, -g))
    def __matmul__(self, other): return Tensor(self.data @ other.data, (self, other), lambda g:(g @ other.data.T, self.data.T @ g))
    def relu(self): return Tensor(np.maximum(0, self.data), (self,), lambda g: (g * (self.data > 0),))
    def square(self): return Tensor(self.data**2, (self,), lambda g: (2 * self.data * g,))
    def mean(self): return Tensor(np.mean(self.data), (self,), lambda g: (g * np.ones_like(self.data) / self.data.size,))
    def backward(self):
        topo, visited=[], set()
        def build_topo(v):
            if v not in visited:
                visited.add(v)
                for child in v._children: build_topo(child)
                topo.append(v)
        build_topo(self)
        self.grad = np.ones_like(self.data) 
        for v in reversed(topo):
            for child, g in zip(v._children, v._backward(v.grad)): child.grad += unbroadcast(g, child.data.shape) # += so a tensor used twice gets both grads

def unbroadcast(g, shape): # numpy stretched this input in the forward pass so sum the grad back down to its shape
    while g.ndim > len(shape): g = g.sum(axis=0) # numpy added a dim in front: grad (100, 10) for input (10,) -> (10,)
    for axis, size in enumerate(shape):
        if size == 1: g = g.sum(axis=axis, keepdims=True) # numpy copied a size-1 dim: grad (100, 10) for input (1, 10) -> (1, 10)
    return g

rng = np.random.default_rng(1337)
x = np.linspace(-1, 1, 100, dtype=np.float32).reshape(-1, 1) 
y = 2 * x + 1
w1, b1 = Tensor(rng.uniform(-1, 1, (1, 10))), Tensor(np.zeros((1, 10))) # 1 input neuron, 10 hidden neurons
w2, b2 = Tensor(rng.uniform(-1, 1, (10, 1))), Tensor(np.zeros((1, 1))) # 10 hidden neurons, 1 output neuron
for epoch in range(100):
    loss = (((Tensor(x) @ w1 + b1).relu() @ w2 +b2) - Tensor(y)).square().mean() 
    loss.backward()
    for param in [w1, b1, w2, b2]: param.data -= 0.01 * param.grad; param.grad = 0
    print(f"epoch {epoch:3d} | loss {loss.data:.5f}")
