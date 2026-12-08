# step through ONE backward pass on a tiny graph and print every node as it pushes grad to its children.
# model: pred = w*x + b, loss = (pred - y)**2, one sample. small enough to check by hand.
from micrograd_test import Value


def op(v):
    # recover the op from the closure name, e.g. 'Value.__mul__.<locals>._backward' -> 'mul'
    return v._backward.__qualname__.split(".")[1].strip("_") if v._prev else "leaf"


def topo(root):
    # same dfs post order as Value.backward()
    order, seen = [], set()
    def build(v):
        if v not in seen:
            seen.add(v)
            for c in v._prev:
                build(c)
            order.append(v)
    build(root)
    return order


x, y = 0.5, 2.0 # one sample from y = 2x + 1
w, b = Value(-0.3), Value(0.8)
pred = w * x + b
loss = (pred - y) ** 2

nodes = topo(loss) # loss is the root of the graph .
names = {id(w): "w", id(b): "b", id(pred): "pred", id(loss): "loss"}
n = 0
for v in nodes: # leftover nodes: constants (x, -y) and intermediates (n1, n2, ...)
    if id(v) not in names:
        if v._prev:
            n += 1
        names[id(v)] = f"n{n}" if v._prev else f"const({v.data:g})"
name = lambda v: names[id(v)]

print("FORWARD (topo order, leaves first)")
for v in nodes:
    kids = ", ".join(sorted(name(c) for c in v._prev))
    print(f"  {name(v):10s} = {op(v)}({kids})".ljust(40) + f"data {v.data:+.4f}" if v._prev
          else f"  {name(v):10s}   leaf".ljust(40) + f"data {v.data:+.4f}")

print("\nBACKWARD (reversed topo: loss first, each node pushes its grad to its children)")
loss.grad = 1
print("  loss.grad = 1 (dloss/dloss)")
for v in reversed(nodes):
    if not v._prev:
        continue
    before = {id(c): c.grad for c in v._prev}
    v._backward()
    pushes = ", ".join(f"{name(c)} {before[id(c)]:+.4f} -> {c.grad:+.4f}" for c in sorted(v._prev, key=name))
    print(f"  {name(v):10s} ({op(v):4s}, grad {v.grad:+.4f})  pushes:  {pushes}")

err = pred.data - y
print("\nCHECK BY HAND (chain rule)")
rows = [
    ("dloss/dpred = 2*(pred - y)", f"2*({pred.data:+.4f} - {y})", 2 * err, pred.grad),
    ("dloss/dw    = dloss/dpred * x", f"{2*err:+.4f} * {x}", 2 * err * x, w.grad),
    ("dloss/db    = dloss/dpred * 1", f"{2*err:+.4f} * 1", 2 * err, b.grad),
]
for formula, plugged, hand, engine in rows:
    print(f"  {formula:31s} = {plugged:18s} = {hand:+.4f}   engine: {engine:+.4f}")

# same graph through the real Value.backward() must give the same grads
w2, b2 = Value(-0.3), Value(0.8)
((w2 * x + b2 - y) ** 2).backward()
assert (w2.grad, b2.grad) == (w.grad, b.grad)

print("\nSGD STEPS (lr 0.1): w and b move against their grads, loss drops, grads shrink")
for step in range(6):
    w.grad = b.grad = 0
    loss = (w * x + b - y) ** 2
    loss.backward()
    print(f"  step {step} | w {w.data:+.4f} grad {w.grad:+.4f} | b {b.data:+.4f} grad {b.grad:+.4f} | loss {loss.data:.5f}")
    w.data -= 0.1 * w.grad
    b.data -= 0.1 * b.grad
