# tinygrad leg: hand-building a deep learning framework from tinygrad's 2020 history

> **Read only since 2026-11-30 (plan v3).** Nothing gets built from this file. The study plan's
> tinygrad reading map points at the checkpoint commit ranges below; read them after your
> TensorTonic solution passes. The build loop, guardrail and Progress list are kept for history.

This is the opening of Phase 1 in [study_plan.md](study_plan.md). You retrace how George Hotz
learned deep learning by building tinygrad, starting from its first commit on 2020-10-17. You
write every line of your own framework by hand, in tinygrad's feature order, then debug his
version of the same step. The leg ends when your framework trains a transformer, the point
tinygrad reached on 2020-12-28. Then CS336 A1 starts, in PyTorch as the course designs it.

## Why

- Pleasure and curiosity: learn AI from the ground up, by building it.
- Understanding that sticks without memorising: you can rebuild any piece from a blank file.
- Interviews: frontier-lab research engineer and applied ML/AI engineer loops, at the level of
  a solid ML/AI engineer with 2+ years of experience.
- No deadline. Checkpoints take as long as they take.

## What done looks like

- `~/personal/learning/stackgrad-v2` trains geohot's 2-digit addition transformer (dataset from
  Karpathy's minGPT `play_math`) on numpy and on the GPU through OpenCL, with every op checked
  against torch in tests.
- Size reference: at `4a7cf2e42` (2020-12-31) tinygrad had `tensor.py` 325 lines, `ops_cpu.py`
  240, `ops_gpu.py` 520, `optim.py` 49, `nn.py` 31 (about 1,165 lines, Neural Engine code
  excluded). Expect yours to land near that.
- For every checkpoint: your code passes its tests, geohot's commit runs on today's Python and
  numpy, you can derive its math on paper, and you answered its interview drills.

## Rules

1. You write all framework code. Claude gives hints, math derivations, reviews and quizzes, and
   never writes framework code. Hints escalate: a question first, then the idea, then the math.
2. Your version first, then his. Read the commit message and the test, write yours, pass the
   test. Only then open his diff.
3. torch appears only in tests, as the reference. tinygrad did the same from its fourth commit
   ("we have a test").
4. The old stackgrad (`~/personal/minitorch`) stays closed during this leg.
5. GPU work uses OpenCL through `pyopencl`, as geohot did. Checked on this machine: platform
   `Apple OpenCL 1.2`, device `Apple M4`.
6. Python through `uv`. Notes only, no blog post from this leg.
7. Editor AI (Copilot, Cursor tab, Claude autocomplete) stays off for all study coding.
8. One Claude session per checkpoint. State lives in the Progress list below and in your notes
   files, so each session starts by reading them.

## Guardrail

This leg must not turn into an endless project.
- Log your hours at the top of each checkpoint's notes file.
- Two-week rule: if a checkpoint passes two weeks, climb the hint ladder to the end, finish it,
  write down the gap, and move on.
- Checkpoints 8, 9, 13 and 14 are skippable. Checkpoints 15 (transformer) and 16 (minimal op
  set) are not.
- After checkpoint 6, review your logged hours with Claude and decide which skippable
  checkpoints to drop.

## The checkpoint loop

1. **Prep.** Watch or read the assigned resource, if the checkpoint has one.
2. **Math.** Claude walks through the derivation in chat (your math is rusty), you redo it on
   paper.
3. **Build yours.** Read only the commit messages and his test. Write your version in
   stackgrad-v2 and make the test pass.
4. **Debug his.** Check his commit out in a worktree:
   `git -C ~/personal/learning/tinygrad worktree add ../tg-<hash> <hash>`. Fix whatever bit-rot stops it
   running on Python 3.12 and numpy 2. Step through one forward and one backward pass in a
   debugger.
5. **Diff.** Compare your code with his. Write down one thing he did better and one thing you
   did better.
6. **Drill.** Claude asks 3-5 questions in chat. You answer the interview drills on paper. You
   solve the matching TensorTonic problems (Claude picks them from TensorTonic's list when you
   reach the checkpoint).
7. **Log.** Write `stackgrad-v2/notes/NN-<slug>.md`: your answers, the bugs you hit, the numbers
   you measured. Claude adds the checkpoint's review cards to `notes/question_bank.md`. Tick the
   checkpoint below.

Every checkpoint lists its tinygrad commits as `first..last`. View them with
`git -C ~/personal/learning/tinygrad log --reverse -p first^..last`.

## Checkpoints

### 0. Setup

- Claude creates the empty repo `stackgrad-v2` with `uv`, `pytest`, `torch` (tests only),
  `pyopencl`, a `CLAUDE.md` holding the rules above, and a `notes/` folder. No framework code.
- tinygrad is already cloned at `~/personal/learning/tinygrad` with full history (153 MB, 15,819
  commits).
- Bit-rot you will meet: the MNIST URLs in the 2020 code (`yann.lecun.com`) return 404 now.

### 1. Tensor and Function: `1bb258350`

- Build: a `Tensor` that wraps a numpy array, a `Function` with `forward` and `backward`, ops
  registered as Tensor methods, then `dot` and `sum`.
- Math: the matmul gradient. For `Y = X @ W`, derive `dL/dX` and `dL/dW` and check their shapes.
- His code: 76 lines with at least three bugs. Find them before you read the next day's commits.
  Work out how `functools.partialmethod` turns `Function.apply`'s `self` into a Tensor.
- Drill: for `X` of shape (B, in) and `W` of shape (in, out), give every gradient's shape and
  the FLOPs of the forward and backward passes.

### 2. Backward through a graph, and a test: `3b81dbe41..593942779`

- Build: `Tensor.backward()` that walks the graph, plus `ReLU`, `Mul`, `LogSoftmax`, and a test
  that compares your values and gradients with torch.
- Math: the logsoftmax gradient, and why subtracting the max keeps `exp` from overflowing.
- Watch: Karpathy, *makemore part 1* (bigrams: negative log likelihood, broadcasting).
- Read: Goodfellow, *Deep Learning* (free at deeplearningbook.org), 6.5 "Back-Propagation and
  Other Differentiation Algorithms" and 4.1 "Overflow and Underflow".
- Drill: derive softmax plus cross-entropy backward on paper. Why does a graph walk need a
  topological order once a tensor feeds two ops?

### 3. MNIST, SGD and Adam: `1ea9ab3e9..cc9054e3e`

- Build: an MNIST loader, `Add`, a 2-layer MLP, NLL loss as a one-hot multiply, an `SGD`
  class, `Adam`.
- Math: Adam's moment estimates and bias correction.
- Watch: Karpathy, *makemore part 2* (MLP). CS336 lecture 1 (overview, tokenization) and
  lecture 2 (PyTorch, resource accounting): count your MLP's FLOPs and bytes per step.
- Read: Goodfellow, *Deep Learning*, 8.3 "Basic Algorithms" (SGD, momentum) and 8.5 "Algorithms
  with Adaptive Learning Rates" (Adam).
- After yours works: geohot's stream "tinygrad and more neural networks from scratch"
  (2020-10-18) covers this day of commits. Claude confirms the link when you get here.
- Drill: bytes of optimizer state per parameter for SGD and for Adam. Why does Adam divide by
  `1 - beta^t`?

### 4. Conv2d forward: `5c2ac48c1..4faf3a0ae`

- Build: a loop-based conv2d forward, then remove one loop.
- Watch: the CNN recap playlist from your Computer Vision section.
- Drill: the conv output-size formula with padding and stride. FLOPs of one conv layer.

### 5. Conv2d backward and gradcheck: `e3110c992..d91902948`, plus `93bc3c22a..4bdb524da`

- Build: conv2d backward (geohot's message: "lol i mostly guessed and made shapes match"),
  `reshape`, layer init for every size, and a numerical-Jacobian gradcheck (the second range,
  contributed by 0xNaN).
- Math: conv backward with respect to the input and the weights.
- Watch: Karpathy, *makemore part 3* (activations, gradients, BatchNorm), then *part 4* (Becoming
  a Backprop Ninja), the best fit for rusty backprop math.
- Drill: why central differences beat forward differences, and which epsilon works in float32
  versus float64.

### 6. 98% on MNIST: `dc325af39..21ebb0b76`

- Build: train a convnet to 98% test accuracy.
- Measure: your seconds to 98%. His commit message claims 24 seconds on his machine.
- Bit-rot: his `test_mnist.py` at `21ebb0b76` trains, then crashes under numpy 2 at the
  progress-bar print.
- Drill: why init scale changes whether a deep net trains.

### 7. Ops module, pooling, stride: `5216a1d9f..1654008c1` (skip the im2col commits)

- Build: split ops out of the tensor file, `max_pool2d`, `avg_pool2d`, conv stride.
- Math: max-pool backward needs an argmax mask. Avg-pool backward spreads the gradient evenly.
- Drill: pooling and stride output shapes. What gradient reaches the non-max inputs?

### 8. The fast-conv detour (skippable): `67506eb6b..567707a5f`

- Build: an im2col conv, then profile against torch ("2 to 3x slower than torch").
- His arc: "finally, fast convs", then "woah, fastconv is wrong", then "if you want fast convs,
  revert this". Work out why he deleted the faster code.
- Read: CS231n's conv notes, section "Implementation as Matrix Multiplication" (not in your
  plan). Optional: Drepper's *cpumemory*, the CPU caches section (Phase 2 resource).
- Drill: im2col memory blow-up factor for a K x K kernel at stride 1. Why does a numpy loop lose
  to one big matmul?

### 9. EfficientNet inference (skippable): `f9788eba1..06928cf3c`

- Build: `parameters()`, sigmoid, swish, BatchNorm at inference, `pad2d`, `sqrt` and `div`
  written with `pow`, pretrained-weight loading. Classify his cat picture.
- His debugging arc: "try to recognize cat. do not succeed", "it thinks it's washer", "now is
  mousetrap", "ENET WORKS".
- Read: the EfficientNet paper (arXiv 1905.11946), the vision paper geohot's README links.
- Drill: BatchNorm in training versus inference. How do you find the broken layer in a model
  port?

### 10. First GPU ops: `e01e35e54..1d793b857`

- Build: move tensors to the GPU, OpenCL kernels as Python strings for elementwise ops and
  matmul, SGD running on the GPU.
- Teach in chat: the OpenCL execution model (work-items, global and local sizes, host-to-device
  copies).
- Watch: CS336 lecture 5 (GPUs).
- Drill: why a GPU loses to numpy on tiny ops.

### 11. GPU logsoftmax and convs: `82fc842b4..94d44c97b`

- Build: logsoftmax, conv forward and `pad2d` on the GPU.
- Watch: CS336 lecture 6 (kernels, Triton).
- Drill: how do you compute a sum reduction in parallel?

### 12. Broadcasting and unbroadcast: `19c295031..17bf90dbe`

- Build: broadcasting binary ops on CPU and GPU, `unbroadcast` in backward, the no-broadcast
  fast path (`a35425189`).
- Math: why the gradient of a broadcast is a sum over the broadcast axes.
- Drill: numpy broadcasting rules on four shape pairs, plus the backward shape for each.

### 13. Debug tooling and buffers (skippable): `f7d10d563..51daaa43d`

- Build: a `DEBUG` env flag, a mini profiler, a `GPUBuffer` class, reshape without copies,
  compiled-kernel caching, the memory-leak fix and its gc test.
- Measure: your speedup from kernel caching. His commit claims 25%.
- Drill: how does an autograd graph leak memory?

### 14. Serious MNIST with BatchNorm training (skippable): `0e02f394e..9a64d13b9`

- Build: BatchNorm in training mode, conv biases, the "serious" MNIST model.
- Math: BatchNorm backward (you met it in makemore part 4).

### 15. Transformer: `2f1b2c0a3..51bf164b7`

- Build: transpose, batched matmul, one-hot embeddings, attention, layernorm, dropout. Train on
  2-digit addition.
- His arc: "layernorm fixes transformer instability", "fix layernorm to not be batchnorm and it
  breaks", "it's better if i don't train the embedding", "it works! forgot the sqrt".
- Watch: Karpathy, *Let's build GPT*. Read: *Life of a Token*, the transformer parts of Alisa's
  LLM notes, *Attention Is All You Need* (arXiv 1706.03762, the language paper geohot's README
  links). CS336 lecture 3 (architectures, hyperparameters).
- Drill: attention shapes end to end. Why scale by `sqrt(d_k)`? LayerNorm versus BatchNorm.

### 16. The minimal op set: `36579f66b..4a7cf2e42`, plus `593233b66` and `fafece9db`

geohot started this mid-transformer: the two single commits land on 2020-12-28, between the
transformer commits.

- Build: make `log` and `exp` first-class ops, turn avgpool and others into compositions of
  them, add `max` and `slice`, rename Dot to Matmul. Count your primitive ops.
- Drill: which ops are primitives and which are sugar? Name three ops whose backward is
  non-obvious.

## After this leg: the rest of Phase 1

See [study_plan.md](study_plan.md), Phase 1, for what follows: the Karpathy tokenizer video,
CS336 A1 in PyTorch, Let's reproduce GPT-2, and ViT in stackgrad-v2.

## Skipped on purpose

- Apple Neural Engine reverse engineering (Dec 2020, about 60 commits): hardware RE, not deep
  learning.
- 2021: ops_torch, the per-device Buffer refactor, early Metal, ViT. ViT returns in your Computer
  Vision section.
- Contributor CI and packaging commits.

## Approaches considered

- Learning arc (Oct 2020 to end of 2021) versus compiler arc (2022-2024: lazy evaluation,
  ShapeTracker, linearizer, UOps) versus everything to today. You picked the learning arc, cut
  at the transformer, because it shows how geohot learned deep learning.
- Per checkpoint: yours first versus his first versus mixed. You picked yours first, since it
  stays closest to how he learned, with no reference.
- Retyping his code versus writing your own in his order. You picked your own code in his order.

## Resources

- Karpathy, Neural Networks: Zero to Hero: https://karpathy.ai/zero-to-hero.html (micrograd done)
- CS336 Spring 2025: https://cs336.stanford.edu/spring2025
- CS231n conv notes: https://cs231n.github.io/convolutional-networks/
- Goodfellow, Bengio, Courville, *Deep Learning*: https://www.deeplearningbook.org (sections
  listed per checkpoint, never cover to cover: it predates transformers)
- Life of a Token, Alisa's LLM notes, CNN recap playlist, Drepper: links in study_plan.md
- TensorTonic: https://www.tensortonic.com
- tinygrad: `~/personal/learning/tinygrad`

## Progress

- [x] 0 Setup
- [ ] 1 Tensor and Function
- [ ] 2 Backward through a graph, and a test
- [ ] 3 MNIST, SGD and Adam
- [ ] 4 Conv2d forward
- [ ] 5 Conv2d backward and gradcheck
- [ ] 6 98% on MNIST
- [ ] 7 Ops module, pooling, stride
- [ ] 8 The fast-conv detour (skippable)
- [ ] 9 EfficientNet inference (skippable)
- [ ] 10 First GPU ops
- [ ] 11 GPU logsoftmax and convs
- [ ] 12 Broadcasting and unbroadcast
- [ ] 13 Debug tooling and buffers (skippable)
- [ ] 14 Serious MNIST with BatchNorm training (skippable)
- [ ] 15 Transformer
- [ ] 16 The minimal op set
