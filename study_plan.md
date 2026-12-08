# study plan

- 20 weeks ~ 5 months, tue 2026-12-01 to sun 2027-04-18
- 8-15 h a week

## how a week works

- understand basic theory if don't know already, write code, stay stuck before reading anything, tinygrad / source read after done,  paper. then revise and do the drill / project, quiz on tensortonic 
- after each week; revise notebook.

## setup

- tensortonic:
  - study plans: [micrograd](https://www.tensortonic.com/study-plans/autograd-from-scratch) (free), [pytorch sheet](https://www.tensortonic.com/study-plans/pytorch-basics), [cracking ml](https://www.tensortonic.com/study-plans/cracking-ml), [cracking dl](https://www.tensortonic.com/study-plans/cracking-dl), [cracking cv](https://www.tensortonic.com/study-plans/cracking-cv), [language modeling from scratch](https://www.tensortonic.com/study-plans/language-modeling-from-scratch) (free), [inference engineering](https://www.tensortonic.com/study-plans/cracking-inference), [probability & statistics](https://www.tensortonic.com/study-plans/math-probability), [optimization](https://www.tensortonic.com/study-plans/math-optimization), [cracking nlp](https://www.tensortonic.com/study-plans/cracking-nlp), [cracking rl](https://www.tensortonic.com/study-plans/cracking-rl) (ppo and rlhf only)
  - [tt500 roadmap](https://www.tensortonic.com/roadmap?sheet=tt500): only for single problems the plans above don't have (calibration, leakage, retrieval, mlops). search the title on tt
  - filler sheets (if need to revise): [numpy](https://www.tensortonic.com/study-plans/numpy-basics), [pandas](https://www.tensortonic.com/study-plans/pandas-basics), [sql](https://www.tensortonic.com/study-plans/sql-basics), [linear algebra](https://www.tensortonic.com/study-plans/math-linear-algebra), [calculus for ml](https://www.tensortonic.com/study-plans/math-calculus)
  - [projects](https://www.tensortonic.com/projects): tiny vit, object detector back half, tiny gpt, moe lm, memory-efficient training, fine-tune an llm, flashattention, 4-bit quantization, rag, react agent, mcp server, inference server. more under "extra projects"
  - [ml system design](https://www.tensortonic.com/ml-design), [mock assessments](https://www.tensortonic.com/assessments), [guides](https://www.tensortonic.com/guides) (interview q&a pages, used in revise)
- tinygrad clone at `~/personal/learning/tinygrad`. read a checkpoint with `git -C ~/personal/learning/tinygrad log --reverse -p FIRST^..LAST`, on the weekend, not right after a pass. one line in notes: what he did differently
- cs336 spring 2026 lectures: [youtube playlist](https://www.youtube.com/watch?v=JuoVZkPBiKk&list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV), [course site](https://cs336.stanford.edu/). the tt lm plan follows these one for one. 
- karpathy zero to hero: [micrograd](https://youtu.be/VMj-3S1tku0), [makemore 1](https://youtu.be/PaCmpygFfXo), [makemore 2](https://youtu.be/TCH_1BHY58I), [makemore 3](https://youtu.be/P6sfmUTpUmc), [makemore 4](https://youtu.be/q8SA3rM6ckI), [let's build gpt](https://www.youtube.com/watch?v=kCc8FmEb1nY), [gpt tokenizer](https://youtu.be/zduSFxRajkE)
- goodfellow *deep learning*, free at [deeplearningbook.org](https://www.deeplearningbook.org). sections only
- [alisa's book of llms](https://alisawuffles.notion.site/alisa-s-book-of-llms): short interview-style notes on every dl/llm topic in this plan. each week's revise names the sections. [alisa's math notes](https://alisawuffles.notion.site/math-notes) for the math round
- [statquest](https://www.youtube.com/@statquest) for any classic ml or stats topic that feels shaky
- [mlquestions cv section](https://github.com/andrewekhalel/MLQuestions) for cv rapid-fire
- books in `~/Desktop/books/`, chapters only, named in each week: designing ml systems (`designingml.pdf`), ai engineering (`AI Engineering.pdf`), agents book (`AgenticAI.pdf`), raschka (`Building LLMS.pdf`), hands-on llms (`Hands on LLMs.pdf`), fine-tuning handbook (`LLM_interview_book.pdf`), fastapi book (`fastapi.pdf`)
- notes go in `notes/week-NN.md`. drills go in `drills/`
- `coverage.csv`: one row per topic. 

## block 1: autograd and pytorch (weeks 1-3)

### week 1 · dec 1-6 · autograd

read first (only if new)
- karpathy micrograd video, just the parts i forgot ✅
- [cs231n backprop notes](https://cs231n.github.io/optimization-2/) ✅
- goodfellow 6.5 (back-propagation), 4.1 (overflow and underflow)

tt
- micrograd: all 25
- cracking ml: linear regression from scratch, logistic regression from scratch, ridge regression

source (weekend) 
- tinygrad ckpt 1 `1bb258350`, ckpt 2 `3b81dbe41..593942779` (after "run reverse-mode autodiff") ✅

revise
- alisa's book: backpropagation, gradients
- why does backward need a topological order once a node feeds two ops? → tt "topologically sort a computation dag" theory
- why do gradients accumulate with += ? → tt "accumulate shared-path gradients"
- central vs forward differences, which epsilon in float32 vs float64? → tt "estimate a scalar derivative" theory
- gradient of mse (linear reg) and bce (logistic reg)? → cracking ml theory tabs

done when
- [ ] micrograd passes, and out loud with no notes: how backward walks the graph, why topological order, why +=
- [ ] on paper: `Y = X @ W`, X (B, in), W (in, out): dL/dX, dL/dW, shapes, forward and backward flops

log: solved __/28 · hardest: __ · missed: __

### week 2 · dec 7-13 · pytorch I

read first (only if new)
- karpathy makemore 1 (bigrams, nll, broadcasting)

tt
- pytorch sheet: foundations, building blocks, training loop (15)
- cracking ml: lasso regression, softmax regression, knn classifier

source (weekend)
- tinygrad ckpt 3 `1ea9ab3e9..cc9054e3e` (mnist, sgd, adam), after "mini training loop"

revise
- alisa's book: activation functions, numerical stability and other tricks
- why subtract the max before exp in softmax? → goodfellow 4.1
- l1 vs l2: which gives sparse weights and why? → goodfellow 7.1
- knn prediction time and memory? → cracking ml knn theory
- what does `model.eval()` change that `torch.no_grad()` doesn't? → tt pytorch theory tabs

done when
- [ ] out loud: a training loop step by step, and what `eval()` and `no_grad` each change
- [ ] on paper: softmax + cross-entropy backward ends at `p - y`

log: solved __/18 · hardest: __ · missed: __

### week 3 · dec 14-20 · pytorch II

read first (only if new)
- karpathy makemore 2 (mlp)
- goodfellow 8.3 (sgd, momentum), 8.5 (adaptive learning rates)

tt
- pytorch sheet: training infrastructure, advanced, sequence and structure (15)
- optimization: adam optimizer, adamw (decoupled weight decay)
- cracking ml: gaussian naive bayes, averaged perceptron, linear discriminant analysis

paper
- [adam](https://arxiv.org/abs/1412.6980) sec 2-3, [adamw](https://arxiv.org/abs/1711.05101) sec 2

drill
- torchleet `cuda-amp` and `save-model` (`~/personal/learning/TorchLeet`, problem statement cell only, blank file in `drills/`)

revise
- alisa's book: optimizers, learning rate
- why does adam divide by `1 - beta^t`? → adam sec 3
- adam's l2 vs adamw's decoupled decay → adamw sec 2
- bytes of optimizer state per parameter, sgd+momentum vs adam? → adam sec 2
- why divide the loss by the number of accumulation steps? → tt "gradient accumulation"
- why fp16 needs a loss scaler and bf16 doesn't → torchleet cuda-amp notes
- naive bayes' independence assumption and when it hurts → statquest
- [pytorch interview questions](https://www.tensortonic.com/guides/pytorch-interview-questions): answer each before reading
- redo: hardest from week 2

done when
- [ ] out loud: adam's update with bias correction, and what adamw changes
- [ ] amp loop runs with GradScaler, reloaded checkpoint gives the exact same eval loss
- [ ] blog: "What happens when you call loss.backward()?" (graph → gradients → adam step → fp16 loss scaling, with my amp drill)

log: solved __/20 · hardest: __ · missed: __

## block 2: deep learning (weeks 4-6)

### week 4 · dec 21-27 · nn foundations + mock 1

read first (only if new)
- karpathy makemore 3 (activations, gradients, batchnorm)
- [why is my training loss not decreasing?](https://www.tensortonic.com/guides/training-loss-not-decreasing)

tt
- cracking dl: neural network foundations (10)
- optimization: gradient clipping, cosine annealing with warm restarts
- cracking ml: svm with hinge loss, permutation feature importance, decision tree classifier (cart)

paper
- [he init](https://arxiv.org/abs/1502.01852) sec 2.2, [batchnorm](https://arxiv.org/abs/1502.03167) sec 3

mock 1 (sunday, 45 min, ai off, blank file)
- pytorch mnist mlp: Dataset and DataLoader, train loop, eval loop (`eval()` + `no_grad`), gradient clipping, lr warmup, save and load a checkpoint
- pass = runs, loss drops, reloaded model gives the same eval accuracy to the last digit. what i had to look up goes in "missed"

revise
- xavier vs he init, which one for relu? → he paper sec 2.2
- what makes gradients vanish or explode? → makemore 3
- batchnorm in train vs eval → batchnorm sec 3.1
- why inverted dropout scales at train time → tt "dropout" theory
- bias vs variance: how to tell from train and val curves → [ml interview questions](https://www.tensortonic.com/guides/machine-learning-interview-questions)
- gini vs entropy → statquest decision trees
- redo: hardest from weeks 3 and 1

done when
- [ ] out loud: why he init for relu, batchnorm in train vs eval
- [ ] mock 1 passes

log: solved __/15 · hardest: __ · missed: __

### week 5 · dec 28-jan 3 · cnns and rnns

read first (only if new)
- karpathy makemore 4 (backprop ninja)
- [cs231n conv notes](https://cs231n.github.io/convolutional-networks/)

tt
- cracking dl: convolutional networks (8), recurrent networks (4)
- cracking ml: decision tree regressor, bagging classifier, random forest from scratch

source (weekend)
- tinygrad ckpt 4 `5c2ac48c1..4faf3a0ae` (conv forward), ckpt 5 `e3110c992..d91902948` (conv backward), ckpt 7 `5216a1d9f..1654008c1` (pooling, stride), after "2d convolution from scratch"

paper
- [resnet](https://arxiv.org/abs/1512.03385) sec 3

revise
- alisa's book: rnns, lstm, vs. transformers
- conv backward with respect to input and weights → cs231n, tinygrad ckpt 5
- why stacks of 3x3 beat one big kernel → mlquestions cv
- why residual connections help optimization → resnet sec 3.1
- what gradient reaches the non-max inputs of max pool → tinygrad ckpt 7
- how lstm gates fix vanishing gradients → tt "lstm cell" theory
- bagging vs boosting: which cuts variance → statquest random forests
- redo: hardest from weeks 4 and 2

done when
- [ ] out loud: conv backward for input and weights, why residuals help
- [ ] on paper: conv output size with padding and stride; params of a 3x3 conv 64→128 with bias (73,856)

log: solved __/15 · hardest: __ · missed: __

### week 6 · jan 4-10 · transformers, generative, advanced

read first (only if new)
- raschka, [understanding positional embeddings](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings), before rope

tt
- cracking dl: transformers (7), generative models (3), advanced (3)
- cracking ml: adaboost, gradient boosted regressor, stacking ensemble
- project: [build a tiny vision transformer](https://www.tensortonic.com/projects/tiny-vit-from-scratch)

source (weekend)
- tinygrad ckpt 14 `0e02f394e..9a64d13b9` (batchnorm training), ckpt 15 `2f1b2c0a3..51bf164b7` (transformer). ckpt 12 `19c295031..17bf90dbe` (broadcasting) if i hit a broadcasting bug

paper
- [attention is all you need](https://arxiv.org/abs/1706.03762) sec 3, [layernorm](https://arxiv.org/abs/1607.06450) skim

revise
- why scale attention by sqrt(d_k) → attention 3.2.1
- layernorm vs batchnorm in a transformer → layernorm paper
- how rope encodes relative position → raschka
- vae reparameterization trick → tt "variational autoencoder forward pass" theory
- what a boosting round fits → statquest gradient boost
- xgboost vs plain gbm: regularized objective, second-order gradients, split finding → statquest xgboost series
- [deep learning interview questions](https://www.tensortonic.com/guides/deep-learning-interview-questions)
- redo: hardest from weeks 5 and 3

done when
- [ ] out loud: one attention head end to end with shapes, why sqrt(d_k)
- [ ] tiny vit trains, loss curve and accuracy in notes
- [ ] blog: "Why isn't my loss going down?" (init, batchnorm, residuals, and the tiny vit loss curves that taught me them)
- [ ] re-plan: read the missed column for weeks 1-6 and coverage.csv. rewrite weeks 7-20: more time on rows with many job posts and a fail, less on passes

log: solved __/16 · hardest: __ · missed: __

## block 3: computer vision (weeks 7-9)

### week 7 · jan 11-17 · image ops and conv

read first (only if new)
- mlquestions cv section: answer each question first, then read
- cs231n conv notes again: dilated and transposed conv

tt
- cracking cv: image basics and ops (7), convolution and pooling (7)
- cracking ml: k-means, k-means++ init, dbscan

paper
- [mobilenet](https://arxiv.org/abs/1704.04861) sec 3.1 (depthwise separable)

drill
- `receptive_field`: a function that takes a 1-d cnn as (kernel, stride) pairs and returns the receptive field. check: three (3,1) layers → 7, two (3,2) layers → 7

revise
- flops of depthwise separable vs standard conv → mobilenet 3.1
- why transposed conv makes checkerboard artifacts → tt "2d transposed convolution" theory
- translation invariance vs equivariance → mlquestions cv
- align_corners in bilinear resize → tt "bilinear resize" theory
- why k-means converges, and why it can land in a bad minimum → statquest
- redo: hardest from weeks 6, 4 and 1

done when
- [ ] receptive field drill matches the hand math
- [ ] out loud: depthwise separable vs standard conv flops

log: solved __/17 · hardest: __ · missed: __

### week 8 · jan 18-24 · detection and tracking

read first (only if new)
- [kalmanfilter.net](https://www.kalmanfilter.net), the 1-d and multivariate chapters

tt
- cracking cv: detection primitives (7), losses and augmentation (7)
- cracking ml: agglomerative clustering, pca from scratch, gaussian mixture models (em)

paper (two, read closely, then implement the core)
- [faster r-cnn](https://arxiv.org/abs/1506.01497) sec 3: the core is anchors, box encode/decode, nms and roi align, all in this week's tt problems
- [bytetrack](https://arxiv.org/abs/2110.06864) sec 3: the core is the tracker drill below

drill: tracker, blank file `drills/tracker.py`
- constant-velocity kalman filter on boxes (sort's state)
- iou cost + hungarian matching (`scipy.optimize.linear_sum_assignment`), track birth and death
- add bytetrack's second pass on low-score detections
- run on one [mot17](https://motchallenge.net/data/MOT17/) sequence with public detections, score with [py-motmetrics](https://github.com/cheind/py-motmetrics)

revise
- anchor-based vs anchor-free → [fcos](https://arxiv.org/abs/1904.01355) abstract only
- one-stage vs two-stage, why focal loss → tt "sigmoid focal loss" theory
- soft-nms vs nms → tt "soft non-maximum suppression" theory
- roi align vs roi pool → tt "roi align" theory
- what bytetrack adds over sort → bytetrack sec 3
- mota vs idf1 → [py-motmetrics](https://github.com/cheind/py-motmetrics) readme, my drill output
- yolo v10 architecture, the version i use at work → my post [samitmohan.in/blog/yolo](https://samitmohan.in/blog/yolo)
- what i built at work: the pipeline, the model, the numbers, what broke and how i fixed it → my own notes
- redo: hardest from weeks 7, 5 and 2

done when
- [ ] out loud: anchors → rpn → roi align → nms, and what bytetrack adds over sort
- [ ] mota and idf1 for the sort version and the bytetrack version, both in notes

log: solved __/17 · hardest: __ · missed: __

### week 9 · jan 25-31 · modern cv, detector, deployment + mock 2

read first (only if new)
- [cs231n transfer learning](https://cs231n.github.io/transfer-learning/)
- [pytorch onnx export](https://docs.pytorch.org/docs/stable/onnx.html), [tensorrt docs](https://docs.nvidia.com/deeplearning/tensorrt/latest/) (int8 calibration, trtexec)
- designing ml systems ch 6 (model deployment: batch vs online, compression, edge)

tt
- cracking cv: modern cv and vit (7)
- cracking ml: isolation forest, t-sne affinity matrix, k-fold cross-validation
- project: [build an object detector's back half](https://www.tensortonic.com/projects/object-detector-from-scratch) (iou in any box format, decode offsets, label anchors, class-aware nms, average precision, then debug a detector from its numbers)

paper
- [vit](https://arxiv.org/abs/2010.11929) sec 3.1, [clip](https://arxiv.org/abs/2103.00020) sec 2.3, [u-net](https://arxiv.org/abs/1505.04597)

drill: deployment on bqa3
- small detector → onnx, check max abs diff vs torch
- tensorrt fp16 and int8 (calibrate on ~500 real frames)
- trtexec p50/p95 latency and map on a val subset for fp32, fp16, int8. one table in notes

mock 2 (sunday, 60 min, ai off, blank numpy file)
- pairwise iou, nms, multichannel conv2d with stride and padding
- check: paste each into its tt problem. pass = all three green on first submit
- then the tt ml engineer mock assessment

revise
- cnn vs vit inductive bias → vit sec 3.1
- map@0.5 vs map@0.5:0.95 → [coco detection eval](https://cocodataset.org/#detection-eval)
- u-net vs mask r-cnn → papers
- fp16 vs int8: what breaks, why calibration → tensorrt docs, my table
- where latency goes in a detection pipeline → my table
- fine-tune all layers vs only the head → cs231n transfer learning
- knowledge distillation: teacher → student for an edge model, what the loss is → [distillation paper](https://arxiv.org/abs/1503.02531) sec 2
- sam and grounding dino for auto-labeling, and when a foundation model beats training my own yolo (edge latency, cost, accuracy on my classes) → [sam](https://arxiv.org/abs/2304.02643), [grounding dino](https://arxiv.org/abs/2303.05499) abstracts
- [computer vision interview questions](https://www.tensortonic.com/guides/computer-vision-interview-questions)
- redo: hardest from weeks 8, 6 and 3

done when
- [ ] detector project works, and out loud: how map is computed, fp16 vs int8 from my table
- [ ] deployment table filled with measured numbers
- [ ] mock 2 passes
- [ ] blog: "You Only Track Once" (kalman + hungarian + bytetrack on mot17 with my mota / idf1, then fp32 vs fp16 vs int8 from my tensorrt table)

log: solved __/10 · hardest: __ · missed: __

## block 4: probability and statistics (week 10)

### week 10 · feb 1-7 · probability and statistics

read first (only if new)
- alisa's math notes and her book's basic statistics section
- statquest for any test or distribution that feels shaky

tt
- probability & statistics: probability fundamentals (5), distributions (5), sampling and clt (5), hypothesis testing (5), applied statistics (5)
- descriptive statistics (5) is easy, it goes in the filler track

revise
- bayes with a base rate: a 99% accurate test for a 1-in-1000 disease, what does a positive mean → tt "bayes' theorem" theory
- binomial vs poisson vs normal: when each → tt distributions theory
- what mle is, and why the clt lets me use a normal approximation → tt stats theory tabs
- bootstrap ci vs normal ci: when each → tt "bootstrap confidence interval" theory
- what a p-value is and isn't → tt "p-values and significance" theory
- a/b test: sample size, significance, peeking → tt "a/b test significance" theory
- [ml interview questions](https://www.tensortonic.com/guides/machine-learning-interview-questions): the statistics questions
- redo: hardest from weeks 9, 7 and 4

done when
- [ ] out loud: what a p-value is and isn't, bayes with a base rate
- [ ] blog: "How many users does an A/B test need?" (p-values, power, and the ~14,750 per arm behind a 1 point lift)
- [ ] on paper: sample size per arm to detect 10% → 11% conversion at alpha 0.05, power 0.8 (about 14,750)

log: solved __/25 · hardest: __ · missed: __

## block 5: llms (weeks 11-14)

cs336 lecture N before the tt lm section that tests it. lm sections only research labs ask about are skipped (attention alternatives, kernels, parallelism II except zero, scaling laws except critical batch size, data processing). their lectures are slides only.

### week 11 · feb 8-14 · lectures 1-3

read first (only if new)
- karpathy gpt tokenizer. let's build gpt only if the tiny gpt project stalls: the project builds the same model
- cs336 lec 1 (overview, tokenization), lec 2 (pytorch, einops, resource accounting), lec 3 (architectures, hyperparameters)
- scaling book [ch 4: all the transformer math](https://jax-ml.github.io/scaling-book/transformers), questions on paper

tt
- lm: tokenization (2), pytorch and einops (4), architectures (4)
- cracking ml: log loss, auc-roc from scratch, precision-recall curve and average precision
- tt500 metrics: compute confusion matrix with normalization, expected calibration error, pick a threshold under a precision constraint, isotonic regression calibration
- project: [build a tiny gpt from scratch](https://www.tensortonic.com/projects/tiny-gpt-from-scratch). train it end to end and watch the loss curve

paper
- hands-on llms ch 3 (looking inside large language models)
- aleksa gordić, [inside the transformer: the life of a token](https://www.aleksagordic.com/blog/transformer): one modern dense model end to end (rmsnorm, geglu, gqa, rope/yarn, param count, 6N flops). notes in `life_of_token.md`

revise
- alisa's book: the modern transformer lm (architecture, rmsnorm, swiglu, rope), accounting (parameters, activations, flops)
- why bpe instead of characters or words → tokenizer video
- training flops ≈ 6·N·D, where the 6 comes from → lec 2, scaling book ch 4
- pre-norm vs post-norm, rmsnorm vs layernorm → lec 3
- why swiglu shrinks d_ff to 8/3·d → tt "parameter-matched swiglu block" theory
- roc-auc vs pr-auc on imbalanced data, and how to handle class imbalance → designing ml systems ch 3 (class imbalance)
- slice-based evaluation and perturbation tests: what an aggregate metric hides → designing ml systems ch 5 (model offline evaluation)
- what ece measures, when to recalibrate, how to pick a threshold → tt calibration theory tabs
- redo: hardest from weeks 10, 8 and 5

done when
- [ ] out loud: a modern decoder block (rmsnorm, rope, gqa, swiglu) with shapes
- [ ] tiny gpt trained, loss curve and a sample in notes
- [ ] on paper: gpt-2 small parameter count by hand, within 1% of 124m

log: solved __/17 · hardest: __ · missed: __

### week 12 · feb 15-21 · lectures 4-9

read first (only if new)
- cs336 lec 4 (moe part only), lec 5 (gpus, tpus), lec 7 (parallelism), lec 9 (scaling laws)
- lec 6 (kernels) and lec 8 (parallelism II): slides only
- scaling book [ch 1: rooflines](https://jax-ml.github.io/scaling-book/roofline) with its questions, then [ch 12: gpus](https://jax-ml.github.io/scaling-book/gpus), the memory hierarchy and roofline parts
- tt ml-design chapter: a framework for the 45 minutes, before the first case study

tt
- lm: "blockwise online softmax", parallelism I (4), "account for zero memory by stage", "estimate critical batch size". skip the other three gpu problems (occupancy, bank conflicts, coalescing): kernel-level
- cracking ml: regression metrics, missing value imputation, categorical encoding, feature scaling, distance metrics
- project: [build a mixture-of-experts language model](https://www.tensortonic.com/projects/mixture-of-experts-from-scratch)

paper
- [flashattention](https://arxiv.org/abs/2205.14135) sec 3.1, [chinchilla](https://arxiv.org/abs/2203.15556) sec 3

case study (weekend, 45 min timer, answer out loud and record it, then read tt's answer)
- tesla autopilot perception

revise
- alisa's book: flash attention, gpus, parallelism, precision, scaling laws, train memory use
- moe load-balancing loss: what it prevents → lec 4
- online softmax: how flashattention never stores the full attention matrix → flashattention 3.1
- why a fused kernel beats two separate ones → lec 6 slides
- dp vs tp vs pp vs fsdp: what each splits → lec 7-8
- all-reduce = reduce-scatter + all-gather → lec 7
- chinchilla's tokens-per-parameter rule → chinchilla sec 3
- [ml interview questions](https://www.tensortonic.com/guides/machine-learning-interview-questions): classic ml half
- redo: hardest from weeks 11, 9 and 6

done when
- [ ] moe project trains, and out loud: why flashattention is faster with the same math
- [ ] on paper: arithmetic intensity of an (M,K)x(K,N) fp16 matmul and of attention, placed on the 3090's roofline (look up its peak flops and bandwidth, method from scaling book ch 1)
- [ ] on paper: memory to train a 7b model with adam in mixed precision (16 bytes per parameter), then what zero 1, 2 and 3 each cut
- [ ] case study done, one line: what i missed vs tt's answer

log: solved __/12 · hardest: __ · missed: __

### week 13 · feb 22-28 · lectures 10-14 + mock 3

read first (only if new)
- cs336 lec 10 (inference), lec 12 (evaluation)
- lec 11 (scaling laws) and lec 13-14 (data): slides only

tt
- lm: inference (3), evaluation (4)
- tt500 leakage: target encoding, time-based split with a gap, point-in-time feature join, stratified train/test split, recalibrate after negative downsampling
- project: [fit a model in less memory](https://www.tensortonic.com/projects/memory-efficient-training-from-scratch)

paper
- [speculative decoding](https://arxiv.org/abs/2211.17192) sec 2.3

mock 3 (sunday, 60 min, ai off, blank pytorch file)
- causal self-attention and a transformer decoder block, then a kv cache, generate 20 tokens greedily
- pass = cache and no-cache give identical tokens, and my attention passes tt "masked causal attention"

case study (saturday, same format as week 12)
- pinterest visual search

revise
- alisa's book: inference (kv cache, batching and packing, speculative decoding, sampling strategies), inference memory use
- kv cache bytes per token → lec 10
- why decode is bandwidth-bound and prefill compute-bound → lec 10
- speculative sampling acceptance rule → paper 2.3
- what perplexity can't tell you → lec 12
- how target encoding and random splits leak → tt leakage theory tabs, designing ml systems ch 4 (data leakage)
- redo: hardest from weeks 12, 10 and 7

done when
- [ ] memory project works, mock 3 passes, and out loud: kv cache, why decode is bandwidth-bound
- [ ] case study done, one line: what i missed

log: solved __/12 · hardest: __ · missed: __

### week 14 · mar 1-7 · lectures 15-17

read first (only if new)
- cs336 lec 15 (sft, rlhf), lec 16 (rlvr), lec 17 (multimodality). guest lectures 18-19 optional

tt
- lm: mid- and post-training (4), rlvr (3), alignment and multimodality (4). skip the guest lecture section: it repeats inference engineering
- cracking rl: ppo clipped surrogate objective, rlhf and preference optimization (5). dpo and grpo repeat the lm plan: 10 min redo
- project: [fine-tune an llm](https://www.tensortonic.com/projects/llm-finetuning) (lora / qlora on qwen3-4b, on bqa3)

paper
- [dpo](https://arxiv.org/abs/2305.18290) sec 4, [deepseekmath](https://arxiv.org/abs/2402.03300) sec 4.1 (grpo), [lora](https://arxiv.org/abs/2106.09685) sec 4
- [intro to policy gradient for lms](https://ivison.id.au/2026/02/09/policy-gradient.html), [grpo guide](https://gitlostmurali.com/blog/grpo-intro)

drill
- `drills/lora.py` from a blank file: LoRALinear with a frozen base layer, A gaussian, B zeros, scale alpha/r. check: output equals the base layer exactly at init, trainable params = r·(in + out). then compare with raschka appendix e

case study (weekend, same format as week 12)
- instagram visual product tagging

revise
- alisa's book: post-training (policy gradients, ppo, rlhf, grpo, dpo), multimodality
- why mask the prompt out of the sft loss → lec 15, raschka ch 7 (instruction finetuning)
- reward model loss → tt "bradley-terry reward model loss"
- derive the dpo loss from the rlhf objective → dpo sec 4
- ppo vs grpo: what grpo drops → deepseekmath 4.1
- lora's parameter count, why low rank works → lora sec 4, raschka appendix e
- test-time compute: what reasoning models do differently at inference → agents book ch 3 (reasoning llms)
- fine-tuning handbook ch 11-17 (peft, lora, qlora, dora, ppo, dpo, orpo) and appendix a (key formulas): answer each before reading
- clip vs siglip loss → tt "implement the siglip pairwise loss" theory
- [llm interview questions](https://www.tensortonic.com/guides/llm-interview-questions)
- redo: hardest from weeks 13, 11 and 8

done when
- [ ] out loud: rlhf objective → dpo loss, what grpo drops from ppo
- [ ] lora check passes
- [ ] blog: "Fine-tuning on one 3090" (lora / qlora on qwen3-4b: what fit in 24 gb, loss curves, before and after samples)
- [ ] case study done, one line: what i missed

log: solved __/17 · hardest: __ · missed: __

## block 6: inference and serving (weeks 15-16)

### week 15 · mar 8-14 · inference I

read first (only if new)
- reiner pope, [how gpt, claude, and gemini are actually trained and served](https://www.youtube.com/watch?v=xmkSf5IS-zw)
- scaling book [ch 7: all about transformer inference](https://jax-ml.github.io/scaling-book/inference), after the video. questions on paper

tt
- inference engineering: attention architectures (5), efficient transformer components (5), kv cache and decoding (5)
- project: [write flashattention step by step](https://www.tensortonic.com/projects/flash-attention-from-scratch)

paper
- [pagedattention / vllm](https://arxiv.org/abs/2309.06180) sec 4, [ostep ch 18 paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf)

case study (weekend, same format as week 12)
- tiktok content moderation

revise
- alisa's book: reducing kv cache size, flash attention
- kv cache memory for mha vs mqa vs gqa vs mla → tt "calculate kv cache memory" theory
- what fragmentation paged attention fixes → vllm sec 4
- prefix caching: when it helps → tt "prefix cache matching" theory
- top-k vs top-p vs temperature → tt sampling theory
- redo reiner pope's numbers on paper from memory
- redo: hardest from weeks 14, 12 and 9

done when
- [ ] out loud: paged attention, kv cache memory for mha vs gqa
- [ ] case study done, one line: what i missed

log: solved __/15 · hardest: __ · missed: __

### week 16 · mar 15-21 · inference II

read first (only if new)
- sre book [ch 4 slos](https://sre.google/sre-book/service-level-objectives/), [ch 6 monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)

tt
- inference engineering: quantization and gpu performance (5), batching and serving metrics (5), distributed inference systems (5)
- project: [quantize a language model to 4 bits](https://www.tensortonic.com/projects/quantization-from-scratch)

then
- compare the quantization problems with my week 9 tensorrt int8 numbers, one paragraph in notes

case study (weekend, same format as week 12)
- stripe real-time fraud

revise
- symmetric vs asymmetric int8, why per-channel → tt quantization theory
- ttft vs itl vs throughput → tt "compute ttft, tpot, itl" theory
- what happens before the first token, end to end: tokenize, embed, prefill the whole prompt and fill the kv cache, logits, sample → life of a token, lec 10
- continuous vs static batching → tt "simulate continuous batching" theory
- why p95 and not the mean → sre ch 4
- redo: hardest from weeks 15, 13 and 10

done when
- [ ] blog: "How many bits does a model need?" (my 4-bit quantization numbers next to my week 9 tensorrt int8 numbers)
- [ ] quantize project works, and out loud: symmetric vs asymmetric int8, continuous batching
- [ ] case study done, one line: what i missed

log: solved __/15 · hardest: __ · missed: __

## block 7: rag, agents, ai engineering (weeks 17-18)

### week 17 · mar 22-28 · rag

read first (only if new)
- [campusx rag course](https://learnwith.campusx.in/s/courses/69d8037290a183fe36833265/take): chunking, embeddings, vector stores, retrieval, reranking, evaluation
- tt guide [how to build a rag system from scratch](https://www.tensortonic.com/guides/build-a-rag-system-from-scratch)
- fastapi book: intro, pydantic, core endpoints, and the fastapi for ai / ml / rag / llm chapter, with each chapter's interview questions. [official tutorial](https://fastapi.tiangolo.com/tutorial/) as reference
- ai engineering ch 3 (evaluation methodology, ai as a judge) and ch 4 (design your evaluation pipeline), before the golden set

tt
- tt500 retrieval: text chunking, implement bm25 ranking score, precision and recall at k, ndcg, compute mean average precision (map)
- cracking nlp: embeddings and representations (8: bag of words, tf-idf, sentence embeddings, word2vec, glove, fasttext...), evaluation metrics (bleu, rouge), document ranking
- project: [rag from scratch](https://www.tensortonic.com/projects/rag-from-scratch) (chunk, embed, retrieve, grounded context, citation check, retrieval eval, then the langchain + chroma capstone)

paper
- [rag](https://arxiv.org/abs/2005.11401) sec 2

drill
- wrap the capstone in a fastapi `POST /ask` (start from `fastapi/main.py`), put it in a docker image, `docker run` it, curl a question, get an answer with citations
- eval: a 50-question golden set from my own docs. recall@5 and faithfulness, then add a reranker and measure again

case study (weekend, same format as week 12)
- anthropic rag

revise
- chunk size and overlap trade-off → tt rag project, chunking step
- word2vec skip-gram vs cbow, why negative sampling → tt "word2vec" theory, hands-on llms ch 2
- why embeddings work at all: words in similar contexts end up as nearby vectors → hands-on llms ch 2
- bm25 vs dense vs hybrid retrieval → tt bm25 theory, campusx
- why a reranker after retrieval → campusx
- recall@k vs ndcg vs map → tt metric theory tabs
- how to evaluate faithfulness and grounding → tt rag project step 6
- rag vs fine-tuning: when each → [llm interview questions](https://www.tensortonic.com/guides/llm-interview-questions), ai engineering ch 7 (when to finetune)
- redo: hardest from weeks 16, 14 and 11

done when
- [ ] rag project works, and out loud: my pipeline end to end and how i evaluate retrieval
- [ ] the docker container answers with citations
- [ ] golden set: recall@5 and faithfulness before and after the reranker, both in notes
- [ ] case study done, one line: what i missed

log: solved __/15 · hardest: __ · missed: __

### week 18 · mar 29-apr 4 · agents and serving

read first (only if new)
- anthropic, [building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- real python, [async io in python](https://realpython.com/async-io-python/)
- fastapi book: the async programming and background tasks chapter, next to the real python post
- agents book ch 5 (tool usage, mcp) and ch 7 (evaluating agents), with the react and mcp projects

tt
- project: [react agent from scratch](https://www.tensortonic.com/projects/react-agent-from-scratch) (parse step, dispatch tool, state, loop, tool permissions, trajectory eval)
- project: [mcp server from scratch](https://www.tensortonic.com/projects/mcp-server-from-scratch) (json-rpc request, tool descriptor, argument validation, tools/call, resources)
- project: [build an inference server](https://www.tensortonic.com/projects/llm-inference) (load qwen3, api, streaming, request queue)

drill
- make the week 17 `/ask` endpoint async and stream tokens
- hit it with 10 concurrent requests (an asyncio script), write p50/p95 in notes
- sunday: tt ai engineer mock assessment, misses written down

case study (saturday, same format as week 12)
- gmail spam filter

revise
- react loop: when to stop, step limits → tt react project
- tool allowlists and argument validation → tt react step 5, mcp step 3
- mcp vs plain function calling → tt mcp intro
- retries and idempotency for tool calls → anthropic post
- threads vs asyncio vs processes, and the gil → real python
- why stream tokens, why a request queue → tt inference server project
- prompt injection: what a tool-using agent must not trust, and the guardrails → [owasp llm01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), ai engineering ch 5 (defensive prompt engineering)
- structured outputs: json schema for tool arguments and answers, validate with pydantic, retry on failure → my mcp server's argument validation
- cost per request: input and output tokens × price, where prompt caching cuts it → my `/ask` logs
- long context vs rag: when stuffing the whole doc beats retrieval (cost, latency, lost in the middle) → [lost in the middle](https://arxiv.org/abs/2307.03172) abstract, agents book ch 4 (context engineering)
- [ai engineer interview questions](https://www.tensortonic.com/guides/ai-engineer-interview-questions)
- redo: hardest from weeks 17, 15 and 12

done when
- [ ] 3 projects work
- [ ] async endpoint streams, p50/p95 measured
- [ ] ai engineer mock done
- [ ] blog: "An agent is a while loop" (react and an mcp server from scratch, then p50 / p95 of my streaming endpoint under 10 concurrent requests)
- [ ] case study done, one line: what i missed

log: projects __/3 · hardest: __ · missed: __

## block 8: system design and mocks (weeks 19-20, tt plus)

### week 19 · apr 5-11 · system design I + mlops

read first (only if new)
- tt ml-design chapters: clarifying requirements, scale and latency estimates, the metrics chapters
- [ml system design interview questions: 9 worked examples](https://www.tensortonic.com/guides/ml-system-design-interview-questions)
- designing ml systems ch 7 (why ml systems fail in production)
- ai engineering ch 10 (ai engineering architecture and user feedback)

tt
- tt500 mlops: feature store lookup, data drift detection, model versioning, detect train-serving skew, shadow deployment evaluation, etl schema validation, monitoring metrics selection, retraining trigger design
- 7 case studies (7 already done in weeks 12-18): x trending topics, uber eta, airbnb smart pricing, linkedin people you may know, meta ad click, apple notification ranking, amazon product recommendation
- each case study: 45 min timer, answer out loud (record it), then read tt's answer

revise
- data drift vs train-serving skew, and what i'd alert on → tt mlops theory tabs, sre ch 6
- a model that does well offline and badly in production: where to look → tt "detect train-serving skew"
- grade each recording with tt's "common mistakes and what each level shows" chapter
- redo: hardest from weeks 18, 16 and 13

done when
- [ ] 7 designs, one line each: what i missed vs tt's answer
- [ ] out loud: data drift vs train-serving skew, what i'd alert on

log: solved __/8 · designs __/7 · missed: __

### week 20 · apr 12-18 · system design II + final mocks

read first (only if new)
- [how to explain an ml project in an interview](https://www.tensortonic.com/guides/explain-ml-project-in-interview)

tt
- the last 7 case studies: youtube recommendation, google autocomplete, bytedance cost-optimized pipeline, spotify, netflix, facebook news feed, openai distributed training
- mock assessments: ml engineer (retake), research engineer
- [ml coding interview questions: 20 to implement](https://www.tensortonic.com/guides/ml-coding-interview-questions): pick 5 i haven't done, 30 min each, ai off

drill
- work pitch: 5 min deep dive on the beltech pipeline (detection, bytetrack, triton) with my measured numbers. record it, watch it back, redo it once
- final sweep: [aimlinterviews ml coding table](https://github.com/alirezadir/AIMLInterviews/blob/main/src/MLC/ml-coding.md). each problem ~10 min from a blank file, open the answer only for ones i fail, fails go in "missed"

revise
- read: [alisa's job search](https://alisawuffles.github.io/blog/job-search/), [silvia's guide](https://silviasapora.github.io/blog/ml-interviews.html)
- redo: hardest from weeks 19, 17 and 14

done when
- [ ] all case studies, both mocks, 5 coding questions
- [ ] aimlinterviews sweep done, every fail redone once
- [ ] pitch recorded, under 5 min
- [ ] blog: "ML system design in 45 minutes" (21 case studies, and what i kept missing)

log: designs __/7 · missed: __

## filler track (short days)

- numpy sheet (25), done by week 6. every tt problem is numpy, so this pays back first
- pandas sheet (25), done by week 14
- sql sheet (25), done by week 18
- then as far as it gets, in this order: probability & statistics descriptive section (5), linear algebra (30, decompositions and ml applications first), the rest of optimization (21), the rest of cracking nlp (25), calculus for ml (30, skip what micrograd already covered)
- easy python problems on [tt problems](https://www.tensortonic.com/problems) (python filter, easy) as dsa-style warmups
- tt section quizzes for anything finished 2+ weeks ago
- alisa's math notes, next to linear algebra and calculus

