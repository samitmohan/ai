# study plan

goal: interview-ready for ml engineer and computer vision engineer roles at 1+ yoe. ai/llm engineer second, frontier labs as a stretch.

- 18 weeks, tue 2026-12-01 to sun 2027-04-04. start applying the week of 2027-04-05
- 8-15 h a week
- i study on my own. this doc is the whole plan: what to study, what to do, how to check myself

## how a week works

- weekdays, 1-1.5 h: tensortonic (tt) problems
  - try for 25 min with no help. then read the problem's theory tab. open the solution only after a real attempt
  - needed the solution = not done. it goes in the week's log as "hardest" and comes back in redo
- weekend, 3-4 h: lectures, papers, the week's drill, then sunday checks
- short day (under 45 min): 2 redo problems or 2 cracking ml problems
- sunday checks, about 1 h
  - answer the week's "test yourself" questions out loud, then open the pointer and check. wrong = write it under "missed" and ask it again next sunday
  - redo: open a blank tt editor and redo the hardest problem from 1, 3 and 6 weeks ago (from their log lines). 20 min each, timed. fail = it stays on the list
  - take the tt quiz for every section i finished this week
  - fill the log line

## rules

- ai off for all study code: editor autocomplete and chat
- my version first, then the reference (tt solution, tinygrad commit, paper)
- a problem is done when it passes the tt judge without having seen the solution
- if i fall more than a week behind, cut in the order under "if behind". don't drop sunday checks to catch up

## setup

- tensortonic: pro monthly from week 1 (cracking ml and most plans need it). switch to plus for weeks 17-18 (ml system design)
  - homepage prices: pro $12/month, plus $20/month. 4 months pro + 1 month plus ≈ $68. check at checkout
  - plans used: [micrograd](https://www.tensortonic.com/study-plans/autograd-from-scratch) (free), [pytorch sheet](https://www.tensortonic.com/study-plans/pytorch-basics), [cracking ml](https://www.tensortonic.com/study-plans/cracking-ml), [cracking dl](https://www.tensortonic.com/study-plans/cracking-dl), [cracking cv](https://www.tensortonic.com/study-plans/cracking-cv), [language modeling from scratch](https://www.tensortonic.com/study-plans/language-modeling-from-scratch) (free), [inference engineering](https://www.tensortonic.com/study-plans/cracking-inference), [ml system design](https://www.tensortonic.com/ml-design), [mock assessments](https://www.tensortonic.com/assessments)
- tinygrad clone at `~/personal/learning/tinygrad`. read a checkpoint with `git -C ~/personal/learning/tinygrad log --reverse -p FIRST^..LAST`. read it only after my tt solution passes, then write one line in notes: what he did differently
- cs336 spring 2026 lectures: [youtube playlist](https://www.youtube.com/watch?v=JuoVZkPBiKk&list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV), [course site](https://cs336.stanford.edu/). the tt lm plan follows these lectures one for one
- karpathy zero to hero: [micrograd](https://youtu.be/VMj-3S1tku0), [makemore 1](https://youtu.be/PaCmpygFfXo), [makemore 2](https://youtu.be/TCH_1BHY58I), [makemore 3](https://youtu.be/P6sfmUTpUmc), [makemore 4](https://youtu.be/q8SA3rM6ckI), [let's build gpt](https://www.youtube.com/watch?v=kCc8FmEb1nY), [gpt tokenizer](https://youtu.be/zduSFxRajkE)
- goodfellow *deep learning*, free at [deeplearningbook.org](https://www.deeplearningbook.org). sections only, never cover to cover
- [statquest](https://www.youtube.com/@statquest) for any classic ml algorithm that feels shaky
- [mlquestions cv section](https://github.com/andrewekhalel/MLQuestions) for cv rapid-fire
- notes go in `notes/week-NN.md`. drills go in `drills/`
- gpu work (week 9 deployment drill) on bqa3

## block 1: autograd and pytorch (weeks 1-3)

### week 1 · dec 1-6 · autograd

study
- karpathy micrograd video: rewatch only the parts i forgot
- goodfellow 6.5 (back-propagation), 4.1 (overflow and underflow)

do
- tt micrograd: all 25 (derivatives and gradient checks, value objects, neurons, reverse-mode autodiff, accumulation, nn modules, training)
- tt cracking ml: linear regression from scratch, logistic regression from scratch, ridge regression
- tinygrad ckpt 1 `1bb258350` and ckpt 2 `3b81dbe41..593942779`, after "run reverse-mode autodiff" passes

done when
- [ ] micrograd 25/25
- [ ] on paper: for `Y = X @ W` with X (B, in), W (in, out), derive dL/dX and dL/dW and their shapes, and the flops of forward and backward

test yourself
- why does backward need a topological order once a node feeds two ops? → tt "topologically sort a computation dag" theory, micrograd video
- why do gradients accumulate with += ? → tt "accumulate shared-path gradients"
- central vs forward differences, and which epsilon works in float32 vs float64? → tt "estimate a scalar derivative" theory
- gradient of mse for linear regression and of bce for logistic regression? → cracking ml theory tabs

log: solved __/28 · hours __ · hardest: __ · missed: __

### week 2 · dec 7-13 · pytorch I

study
- karpathy makemore 1 (bigrams, nll, broadcasting)

do
- tt pytorch sheet: foundations, building blocks, training loop (15)
- tt cracking ml: lasso regression, softmax regression, knn classifier
- tinygrad ckpt 3 `1ea9ab3e9..cc9054e3e` (mnist, sgd, adam), after "mini training loop" passes

done when
- [ ] 15/15 pytorch
- [ ] on paper: softmax + cross-entropy backward ends at `p - y`

test yourself
- why subtract the max before exp in softmax? → goodfellow 4.1
- l1 vs l2: which one gives sparse weights and why? → goodfellow 7.1
- knn prediction time and memory complexity? → cracking ml knn theory
- what does `model.eval()` change that `torch.no_grad()` doesn't? → tt pytorch theory tabs (dropout, batchnorm)

redo: hardest from week 1

log: solved __/18 · hours __ · hardest: __ · missed: __

### week 3 · dec 14-20 · pytorch II

study
- karpathy makemore 2 (mlp)
- goodfellow 8.3 (sgd, momentum), 8.5 (adaptive learning rates)

do
- tt pytorch sheet: training infrastructure, advanced, sequence and structure (15)
- torchleet `cuda-amp` and `save-model` (in `~/personal/learning/TorchLeet`, read only the problem statement cell, write it from a blank file in `drills/`)
- tt cracking ml: gaussian naive bayes, averaged perceptron, linear discriminant analysis

done when
- [ ] pytorch sheet 30/30
- [ ] amp training loop runs with GradScaler
- [ ] reloading the checkpoint gives the exact same eval loss

test yourself
- why does adam divide by `1 - beta^t`? → [adam paper](https://arxiv.org/abs/1412.6980) sec 3
- bytes of optimizer state per parameter for sgd with momentum and for adam? → adam paper sec 2, cs336 lec 2 later
- why divide the loss by the number of accumulation steps? → tt "gradient accumulation"
- why does fp16 training need a loss scaler and bf16 doesn't? → torchleet cuda-amp notes, pytorch amp docs
- naive bayes' independence assumption and when it hurts → statquest naive bayes

redo: hardest from week 2

log: solved __/18 · hours __ · hardest: __ · missed: __

## block 2: deep learning (weeks 4-6)

### week 4 · dec 21-27 · nn foundations + mock 1

study
- karpathy makemore 3 (activations, gradients, batchnorm)
- [he init paper](https://arxiv.org/abs/1502.01852) sec 2.2, [batchnorm paper](https://arxiv.org/abs/1502.03167) sec 3

do
- tt cracking dl: neural network foundations (10)
- tt cracking ml: svm with hinge loss, permutation feature importance, decision tree classifier (cart)

mock 1 (sunday, 45 min, ai off, blank file)
- pytorch mnist mlp: Dataset and DataLoader, train loop, eval loop (`eval()` + `no_grad`), gradient clipping, lr warmup scheduler, save and load a checkpoint
- pass = runs end to end, loss drops, the reloaded model gives the same eval accuracy to the last digit
- write down everything i had to look up. those go in "missed"

done when
- [ ] 10/10 nn foundations
- [ ] mock 1 passes

test yourself
- xavier vs he init, and which one for relu? → he paper sec 2.2
- what makes gradients vanish or explode in a deep net? → makemore 3
- batchnorm in train vs eval mode → batchnorm paper sec 3.1, makemore 3
- why does inverted dropout scale at train time? → tt "dropout" theory
- gini vs entropy for a split → statquest decision trees

redo: hardest from weeks 3 and 1

log: solved __/13 · hours __ · hardest: __ · missed: __

### week 5 · dec 28-jan 3 · cnns and rnns

study
- karpathy makemore 4 (backprop ninja). the best fit for rusty backprop math
- [cs231n conv notes](https://cs231n.github.io/convolutional-networks/)
- [resnet paper](https://arxiv.org/abs/1512.03385) sec 3

do
- tt cracking dl: convolutional networks (8), recurrent networks (4)
- tt cracking ml: decision tree regressor, bagging classifier, random forest from scratch
- tinygrad ckpt 4 `5c2ac48c1..4faf3a0ae` (conv forward), ckpt 5 `e3110c992..d91902948` (conv backward), ckpt 7 `5216a1d9f..1654008c1` (pooling, stride), after "2d convolution from scratch" passes

done when
- [ ] 12/12
- [ ] on paper: conv output size with padding and stride, and the parameter count of a 3x3 conv from 64 to 128 channels with bias (73,856)

test yourself
- conv backward with respect to the input and the weights → cs231n conv notes, tinygrad ckpt 5
- why stacks of 3x3 kernels beat one big kernel → mlquestions cv
- why residual connections help optimization → resnet sec 3.1
- what gradient reaches the non-max inputs of max pool? → tinygrad ckpt 7
- how lstm gates fix vanishing gradients → tt "lstm cell" theory
- bagging vs boosting: which one cuts variance? → statquest random forests

redo: hardest from weeks 4 and 2

log: solved __/15 · hours __ · hardest: __ · missed: __

### week 6 · jan 4-10 · transformers, generative, advanced

study
- [attention is all you need](https://arxiv.org/abs/1706.03762) sec 3
- raschka, [understanding positional embeddings](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings), before the rope problem
- [layernorm paper](https://arxiv.org/abs/1607.06450), skim

do
- tt cracking dl: transformers (7), generative models (3), advanced (3)
- tt cracking ml: adaboost, gradient boosted regressor, stacking ensemble
- tinygrad ckpt 14 `0e02f394e..9a64d13b9` (batchnorm training), ckpt 15 `2f1b2c0a3..51bf164b7` (transformer). ckpt 12 `19c295031..17bf90dbe` (broadcasting) if i hit a broadcasting bug

done when
- [ ] cracking dl 35/35

test yourself
- why scale attention by sqrt(d_k)? → attention paper 3.2.1
- layernorm vs batchnorm in a transformer → layernorm paper, makemore 3
- how rope encodes relative position → raschka
- the vae reparameterization trick → tt "variational autoencoder forward pass" theory
- what a boosting round fits → statquest gradient boost

redo: hardest from weeks 5 and 3

log: solved __/16 · hours __ · hardest: __ · missed: __

## block 3: computer vision (weeks 7-9)

### week 7 · jan 11-17 · image ops and conv

study
- mlquestions cv section: answer each question first, then read
- cs231n conv notes again: dilated and transposed conv
- [mobilenet paper](https://arxiv.org/abs/1704.04861) sec 3.1 (depthwise separable)

do
- tt cracking cv: image basics and ops (7), convolution and pooling (7)
- tt cracking ml: k-means, k-means++ init, dbscan
- drill `receptive_field`: a function that takes a 1-d cnn as (kernel, stride) pairs and returns the receptive field

done when
- [ ] 14/14
- [ ] receptive field matches hand math: three (3,1) layers → 7, two (3,2) layers → 7

test yourself
- flops of depthwise separable vs standard conv → mobilenet 3.1
- why transposed conv makes checkerboard artifacts → tt "2d transposed convolution" theory
- translation invariance vs equivariance, and which part of a cnn gives which → mlquestions cv
- align_corners in bilinear resize → tt "bilinear resize" theory
- why k-means converges, and why it can land in a bad minimum → statquest k-means

redo: hardest from weeks 6, 4 and 1

log: solved __/17 · hours __ · hardest: __ · missed: __

### week 8 · jan 18-24 · detection and tracking

study
- [faster r-cnn](https://arxiv.org/abs/1506.01497) sec 3.1 (anchors, rpn), [fpn](https://arxiv.org/abs/1612.03144) sec 3
- [retinanet](https://arxiv.org/abs/1708.02002) sec 3 (focal loss), [fcos](https://arxiv.org/abs/1904.01355) sec 3.1 (anchor-free)
- [detr](https://arxiv.org/abs/2005.12872) sec 3.1 (hungarian matching), [giou](https://arxiv.org/abs/1902.09630), [mask r-cnn](https://arxiv.org/abs/1703.06870) sec 3 (roi align)
- [sort](https://arxiv.org/abs/1602.00763), [bytetrack](https://arxiv.org/abs/2110.06864) sec 3, [kalmanfilter.net](https://www.kalmanfilter.net)

do
- tt cracking cv: detection primitives (7), losses and augmentation (7)
- tt cracking ml: agglomerative clustering, pca from scratch, gaussian mixture models (em)
- tracking drill, blank file in `drills/tracker.py`
  - constant-velocity kalman filter on boxes (sort's state)
  - iou cost + hungarian matching (`scipy.optimize.linear_sum_assignment`), track birth and death
  - then add bytetrack's second pass that matches low-score detections
  - run on one [mot17](https://motchallenge.net/data/MOT17/) sequence with its public detections, score with [py-motmetrics](https://github.com/cheind/py-motmetrics)

done when
- [ ] 14/14
- [ ] mota and idf1 measured for the sort version and the bytetrack version, both in notes

test yourself
- anchor-based vs anchor-free → fcos intro and 3.1
- one-stage vs two-stage, and why focal loss → retinanet
- soft-nms vs nms → tt "soft non-maximum suppression" theory
- roi align vs roi pool → mask r-cnn sec 3
- what bytetrack adds over sort → bytetrack sec 3
- mota vs idf1: what each one punishes → [idf1 paper](https://arxiv.org/abs/1609.01775) sec 1-2

redo: hardest from weeks 7, 5 and 2

log: solved __/17 · hours __ · hardest: __ · missed: __

### week 9 · jan 25-31 · modern cv, deployment + mock 2

study
- [vit](https://arxiv.org/abs/2010.11929) sec 3.1, [clip](https://arxiv.org/abs/2103.00020) sec 2.3, [u-net](https://arxiv.org/abs/1505.04597)
- [pytorch onnx export](https://docs.pytorch.org/docs/stable/onnx.html), [tensorrt docs](https://docs.nvidia.com/deeplearning/tensorrt/latest/) (int8 calibration, trtexec)
- [cs231n transfer learning](https://cs231n.github.io/transfer-learning/)

do
- tt cracking cv: modern cv and vit (7)
- tt cracking ml: isolation forest, t-sne affinity matrix, k-fold cross-validation
- deployment drill on bqa3
  - small detector → onnx. check max abs diff vs torch output
  - tensorrt engines: fp16, and int8 calibrated on ~500 real frames
  - trtexec latency p50/p95 for fp32, fp16, int8
  - map on a val subset for all three
  - one table in notes: precision, latency p50/p95, map

mock 2 (sunday, 60 min, ai off, blank numpy file)
- pairwise iou, nms, multichannel conv2d forward with stride and padding
- check: paste each into its tt problem (pairwise iou, non-maximum suppression, multichannel 2d convolution). pass = all three green on first submit
- then the tt ml engineer mock assessment

done when
- [ ] cracking cv 35/35
- [ ] deployment table filled with measured numbers
- [ ] mock 2 passes

test yourself
- cnn vs vit inductive bias → vit sec 3.1
- map@0.5 vs map@0.5:0.95 → [coco detection eval](https://cocodataset.org/#detection-eval)
- u-net vs mask r-cnn for segmentation → both papers
- fp16 vs int8: what breaks and why calibration matters → tensorrt docs, my table
- where the latency goes in a detection pipeline (pre-processing, inference, nms) → my table
- when to fine-tune all layers vs only the head → cs231n transfer learning

redo: hardest from weeks 8, 6 and 3

log: solved __/10 · hours __ · hardest: __ · missed: __

## block 4: llms (weeks 10-14)

cs336 lecture N goes before the tt lm section that tests it.

### week 10 · feb 1-7 · lectures 1-3

study
- karpathy let's build gpt, then gpt tokenizer
- cs336 lec 1 (overview, tokenization), lec 2 (pytorch, einops, resource accounting), lec 3 (architectures, hyperparameters)
- [the illustrated gpt-2](https://jalammar.github.io/illustrated-gpt2/)

do
- tt lm: tokenization (2), pytorch and einops (4), architectures (4)
- tt cracking ml: log loss, auc-roc from scratch, precision-recall curve and average precision

done when
- [ ] 10/10
- [ ] on paper: gpt-2 small parameter count by hand, within 1% of 124m

test yourself
- why bpe instead of characters or words → gpt tokenizer video
- training flops ≈ 6·N·D, where the 6 comes from → cs336 lec 2
- pre-norm vs post-norm, rmsnorm vs layernorm → cs336 lec 3
- why swiglu shrinks d_ff to 8/3·d → tt "parameter-matched swiglu block" theory
- roc-auc vs pr-auc on imbalanced data → [google ml crash course](https://developers.google.com/machine-learning/crash-course)

redo: hardest from weeks 9, 7 and 4

log: solved __/13 · hours __ · hardest: __ · missed: __

### week 11 · feb 8-14 · lectures 4-6

study
- cs336 lec 4 (attention alternatives, moe), lec 5 (gpus, tpus), lec 6 (kernels, triton)
- [flashattention](https://arxiv.org/abs/2205.14135) sec 3.1

do
- tt lm: attention alternatives (4), gpus and tpus (4), kernels triton and xla (4)
- tt cracking ml: regression metrics, missing value imputation, categorical encoding

done when
- [ ] 12/12
- [ ] on paper: arithmetic intensity of an (M,K)x(K,N) fp16 matmul and of attention. look up the 3090's peak flops and memory bandwidth and place both on its roofline

test yourself
- moe load-balancing loss: what it prevents → lec 4
- online softmax: how flashattention never stores the full attention matrix → flashattention 3.1
- memory coalescing and bank conflicts → lec 5
- why a fused kernel beats two separate ones → lec 6
- linear attention trade-off vs softmax attention → lec 4

redo: hardest from weeks 10, 8 and 5

log: solved __/15 · hours __ · hardest: __ · missed: __

### week 12 · feb 15-21 · lectures 7-9

study
- cs336 lec 7, 8 (parallelism), lec 9 (scaling laws)
- [chinchilla](https://arxiv.org/abs/2203.15556) sec 3

do
- tt lm: parallelism I (4), parallelism II (3), scaling laws I (4)
- tt cracking ml: feature scaling, distance metrics

done when
- [ ] 11/11
- [ ] cracking ml 35/35
- [ ] on paper: memory to train a 7b model with adam in mixed precision (16 bytes per parameter), then what zero stages 1, 2 and 3 each cut

test yourself
- data vs tensor vs pipeline parallel vs fsdp: what each splits → lec 7-8
- pipeline bubble and how microbatches shrink it → lec 8
- all-reduce = reduce-scatter + all-gather → lec 7
- chinchilla's tokens-per-parameter rule → chinchilla sec 3

redo: hardest from weeks 11, 9 and 6

log: solved __/13 · hours __ · hardest: __ · missed: __

### week 13 · feb 22-28 · lectures 10-14 + mock 3

study
- cs336 lec 10 (inference), lec 11 (scaling laws), lec 12 (evaluation), lec 13-14 (data)

do
- tt lm: inference (3), scaling laws II (4), evaluation (4), data processing (3)

mock 3 (sunday, 60 min, ai off, blank pytorch file)
- causal self-attention and a transformer decoder block, then add a kv cache and generate 20 tokens greedily
- pass = with and without the cache give identical tokens, and my attention passes tt "masked causal attention"

done when
- [ ] 14/14
- [ ] mock 3 passes

test yourself
- kv cache bytes per token for a given model → lec 10
- why decode is bandwidth-bound and prefill is compute-bound → lec 10
- speculative sampling acceptance rule → lec 10, [speculative decoding paper](https://arxiv.org/abs/2211.17192) sec 2.3
- warmup-stable-decay schedule, mup → lec 11
- what perplexity can't tell you → lec 12
- minhash dedup → lec 14

redo: hardest from weeks 12, 10 and 7

log: solved __/14 · hours __ · hardest: __ · missed: __

### week 14 · mar 1-7 · lectures 15-19

study
- cs336 lec 15 (sft, rlhf), lec 16 (rlvr), lec 17 (multimodality), lec 18-19 (guests)
- [dpo](https://arxiv.org/abs/2305.18290) sec 4, [deepseekmath](https://arxiv.org/abs/2402.03300) sec 4.1 (grpo), [lora](https://arxiv.org/abs/2106.09685) sec 4

do
- tt lm: mid- and post-training (4), rlvr (3), alignment and multimodality (4), guest lecture (4)
- lora drill, blank file in `drills/lora.py`: LoRALinear with a frozen base layer, A gaussian, B zeros, scale alpha/r

done when
- [ ] lm plan 62/62
- [ ] lora check: output equals the base layer exactly at init, trainable params = r·(in + out)

test yourself
- why mask the prompt out of the sft loss → lec 15
- derive the dpo loss from the rlhf objective → dpo sec 4
- ppo vs grpo: what grpo drops and what replaces it → deepseekmath 4.1
- lora's parameter count, and why low rank works → lora sec 4
- clip vs siglip loss → tt "implement the siglip pairwise loss" theory

redo: hardest from weeks 13, 11 and 8

log: solved __/15 · hours __ · hardest: __ · missed: __

## block 5: inference and serving (weeks 15-16)

### week 15 · mar 8-14 · inference I

study
- reiner pope, [how gpt, claude, and gemini are actually trained and served](https://www.youtube.com/watch?v=xmkSf5IS-zw)
- [pagedattention / vllm](https://arxiv.org/abs/2309.06180) sec 4
- [ostep ch 18, paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf)

do
- tt inference engineering: attention architectures (5), efficient transformer components (5), kv cache and decoding (5)

done when
- [ ] 15/15
- [ ] redo reiner pope's numbers on paper from memory: rooflines, kv cache bytes, batch size where decode turns compute-bound

test yourself
- kv cache memory for mha vs mqa vs gqa vs mla → tt "calculate kv cache memory" theory
- what fragmentation paged attention fixes → vllm paper sec 4, ostep 18
- prefix caching: when it helps → tt "prefix cache matching" theory
- top-k vs top-p vs temperature → tt sampling problem theory

redo: hardest from weeks 14, 12 and 9

log: solved __/15 · hours __ · hardest: __ · missed: __

### week 16 · mar 15-21 · inference II

study
- sre book [ch 4 slos](https://sre.google/sre-book/service-level-objectives/), [ch 6 monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)

do
- tt inference engineering: quantization and gpu performance (5), batching and serving metrics (5), distributed inference systems (5)
- tt ai engineer mock assessment
- compare the quantization problems with my week 9 tensorrt int8 numbers. one paragraph in notes

done when
- [ ] inference engineering 30/30
- [ ] mock assessment done, misses written down

test yourself
- symmetric vs asymmetric int8, and why per-channel → tt quantization theory
- ttft vs itl vs throughput → tt "compute ttft, tpot, itl" theory
- continuous vs static batching → tt "simulate continuous batching" theory
- why track p95 and not the mean → sre ch 4

redo: hardest from weeks 15, 13 and 10

log: solved __/15 · hours __ · hardest: __ · missed: __

## block 6: system design and mocks (weeks 17-18, tt plus)

### week 17 · mar 22-28 · system design I

study
- tt ml-design chapters: a framework for the 45 minutes, clarifying requirements, scale and latency estimates, the metrics chapters

do
- 10 case studies, cv first: pinterest visual search, instagram visual product tagging, tesla autopilot perception, tiktok content moderation, gmail spam filter, stripe real-time fraud, x trending topics, uber eta, airbnb smart pricing, linkedin people you may know
- for each: timer at 45 min, answer out loud (record it), then read tt's answer

done when
- [ ] 10 designs, one line each in notes: what i missed vs tt's answer

test yourself
- grade each recording with tt's "common mistakes and what each level shows" chapter

redo: hardest from weeks 16, 14 and 11

log: designs __/10 · hours __ · missed: __

### week 18 · mar 29-apr 4 · system design II + final mocks

do
- the other 11 case studies: meta ad click, apple notification ranking, amazon product recommendation, youtube recommendation, google autocomplete, anthropic rag, bytedance cost-optimized pipeline, spotify, netflix, facebook news feed, openai distributed training
- tt mock assessments: ml engineer (retake), research engineer
- work pitch: a 5 min deep dive on the beltech pipeline (detection, bytetrack, triton) with my measured numbers. record it, watch it back, redo it once
- read: [alisa's job search](https://alisawuffles.github.io/blog/job-search/), [silvia's guide](https://silviasapora.github.io/blog/ml-interviews.html), [how to land a frontier lab job](https://vladfeinberg.com/2026/05/10/how-to-land-a-job-at-a-frontier-lab.html)

done when
- [ ] 21/21 case studies
- [ ] both mock assessments
- [ ] pitch recorded, under 5 min

redo: hardest from weeks 17, 15 and 12

log: designs __/11 · hours __ · missed: __

## if behind

cut in this order, one step at a time:
1. tt lm sections least likely at 1+ yoe ml/cv: attention alternatives, parallelism II, scaling laws II, data processing, guest lecture (19 problems). still watch the lectures at 1.5x
2. inference engineering: distributed inference systems (5)
3. cracking dl: recurrent and generative (7)
4. push block 6 back a week. never drop it

## not in this plan

cut on purpose: building my own framework (stackgrad), cs336 assignments as code, gpt-2 reproduction, vit/clip builds, cifar training, qwen and vllm projects, scaling-law sweep, agents/rag projects, ai engineering basics (docker, concurrency), vae/ddpm, dsa (neetcode done). pick any of these up after landing a job, or earlier if a target company's loop asks for it.
