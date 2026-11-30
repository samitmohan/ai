# Study plan

Learn deep learning and LLMs from the ground up by building them, deep enough to pass
frontier-lab research engineer and applied ML/AI engineer interviews at the level of a solid
engineer with 2+ years of experience. No deadline. The previous version lives in
[study_plan_v1.md](study_plan_v1.md).

---

## How the plan runs

**Rules**
1. You hand-write all study code. Claude gives hints, math, reviews and quizzes, and never
   writes your study code.
2. Your version first, then the reference (tinygrad, Karpathy, course solutions).
3. Editor AI (Copilot, Cursor tab, Claude autocomplete) stays off for all study coding.
4. Notes only, no blog posts. Notes go in `~/personal/learning/notes/`, or `notes/` inside the
   repo you are building in.
5. One Claude session per checkpoint or topic. Each session starts by reading this file (its
   checkboxes track progress), the tinygrad leg's progress list while you are in it, and your
   latest notes.

**Definition of done for every topic.** You have learned a topic when you can do four things:
1. Implement: write it from a blank file.
2. Derive: explain the math behind it.
3. Debug: diagnose a broken implementation Claude hands you.
4. Discuss: explain trade-offs, alternatives and failure modes.

The KV-cache checks in Phase 3 show the pattern every topic follows.

**Adapting to you.** The plan bends to your pace and your weak spots.
- [notes/mastery.md](notes/mastery.md) holds one row per topic: hours spent, a pass or fail on
  each of the four parts, and quiz misses. Claude updates it at the end of every session.
- A topic counts as weak if it fails any of the four parts or gets missed in two quizzes. Weak
  topics come back in the next weekly quiz, get extra TensorTonic problems, and get a
  blank-file redo a few sessions later.
- Topics you pass on the first try get compressed: fewer drills, and optional items nearby can
  be skipped.
- Once a month, with the mini-mock, Claude reviews the tracker and proposes concrete edits to
  this file (more time here, less there). You approve them before they land.

**Retention.** Day 4's material should still be yours on day 30.
- Every topic you finish becomes cards in [notes/question_bank.md](notes/question_bank.md):
  questions to answer, derivations to redo on paper, and one piece to rewrite from a blank file.
- Each card comes back after 1, 3, 7, 16, 35, then 90 days while you keep getting it right. A
  miss or a hint sends it back to 1 day.
- Every session opens with up to 20 minutes of due cards, before new material.
  `uv run notes/review.py` lists them.

**A typical week (10-20 h):** 60% building, 20% lectures and reading, 20% interview work.

**Interview work, every week from day 1**
- TensorTonic problems matched to what you just built (Claude picks them).
- AIMLInterviews drills: 41 interview-sized problems from
  [AIMLInterviews](https://github.com/alirezadir/AIMLInterviews), listed under each phase as
  "Drills". Each answer file holds both the prompt and the solution, so say "drill <name>" and
  Claude gives you the prompt and function signature only. Write yours in
  `~/personal/learning/drills/<name>.py` with AI off, add asserts for a normal case and an edge
  case, then open the answer and diff. Its test files import every answer at once, so they
  can't run against a partial set of yours.
- TorchLeet drills: 24 PyTorch problems from [TorchLeet](https://github.com/Exorust/TorchLeet),
  listed as "TorchLeet:" under each phase, starting with the PyTorch drill set. One problem, one
  source: TorchLeet only covers what AIMLInterviews and CS336 A1 don't. Its question notebooks
  come with the code skeleton already written, so "drill <name>" gets you only the problem
  statement. Write it from a blank file in `drills/`, then compare with the solution notebook.
- Paper drills: the derivations and whiteboard questions listed with each checkpoint.
- Weekly: a 15-minute rapid-fire quiz from Claude on the cards you haven't seen for weeks (box 4
  and up), plus everything you missed that week. The sample questions in
  AIMLInterviews' `src/ml-fundamental.md` seed the bank as their topics come up.
- Monthly: a mini-mock run by Claude. One timed ML coding problem with AI off, from a topic you
  finished three or more weeks ago, plus one theory or design round. Once the PyTorch drill set is done, the coding half follows the 60-minute format
  in AIMLInterviews' `src/MLC/pytorch-ml-coding.md`: tensors, preprocessing, metrics, train and
  eval loops, code review. From Phase 3 on, some mocks use OpenAI's reported format: fix the bugs
  Claude plants in a ~300-line transformer, then add a KV cache.
- Classic ML and probability (2-3 h of the weekly 20%): the classic ML module below.

**Machines:** the M4 for numpy and OpenCL work, `bqa3` (RTX 3090, 24 GB) for PyTorch GPU work.
CS336 A2's multi-GPU parts run as several CPU processes with the gloo backend.

**Where code lives:** `~/personal/learning/stackgrad-v2` (your numpy framework), `~/personal/learning/tinygrad`
(reference clone), `~/personal/learning/drills` (your drill answers),
`~/personal/learning/AIMLInterviews` and `~/personal/learning/TorchLeet` (reference clones,
gitignored), one folder per course assignment.

---

## Classic ML module (weekly, alongside Phases 1 and 2)

Per topic: a [StatQuest](https://www.youtube.com/@statquest) video, Alisa's
[math notes](https://alisawuffles.notion.site/math-notes) where the topic is math, then the
four-part definition of done. Silvia Sapora's
[ML interview topics](https://silviasapora.github.io/blog/ml-interviews.html) (General ML and
Linear Algebra groups) is the backstop checklist. Where an item names a Goodfellow section, read
that section of *Deep Learning* (free at [deeplearningbook.org](https://www.deeplearningbook.org)).

Algorithms:
- [ ] Linear regression: derive MSE and its gradient; implement SGD. Goodfellow 5.5 (maximum
  likelihood) shows where MSE comes from.
- [ ] Logistic regression: derive sigmoid, binary cross-entropy and its gradient.
- [ ] Regularization: explain and implement L1 and L2. Goodfellow 7.1, and 7.12 for dropout.
- [ ] KNN: implement prediction; discuss time and memory complexity.
- [ ] Decision trees: information gain, entropy, Gini.
- [ ] Random forests: bagging and feature randomness.
- [ ] Gradient boosting: how boosting works, XGBoost, why it works.
- [ ] SVM: margins and kernel intuition.
- [ ] K-means: implement; explain convergence.
- [ ] PCA: derive the eigenvector and SVD formulations.
- [ ] Naive Bayes: derive predictions with Bayes' rule.

These matter more than the algorithms:
- [ ] Bias versus variance; overfitting and underfitting. Goodfellow 5.4.
- [ ] Data leakage.
- [ ] Train/validation/test split strategies; cross-validation.
- [ ] Class imbalance.
- [ ] Precision, recall, F1, ROC-AUC, PR-AUC.
- [ ] Threshold selection and calibration.
- [ ] Feature scaling and normalization.
- [ ] Missing values and outliers.
- [ ] Distribution shift.
- [ ] Diagnosing a model that does well on training data and poorly in production.

Extra items from AIMLInterviews:
- [ ] Reservoir sampling.
- [ ] Matrix factorization for recommendations (it returns in ML system design).
- [ ] Sample-weighted losses and streaming metrics.

Drills (AIMLInterviews `src/MLC/problems/classic_ml/`), one per item as you finish it:
`linear_regression`, `logistic_regression`, `knn`, `decision_tree_split`,
`gradient_boosting_step`, `kmeans`, `pca`, `multinomial_naive_bayes`, and the SVM and perceptron
notebooks for the algorithms; `dataset_split`, `feature_standardization`,
`categorical_preprocessing`, `binary_metrics_roc_auc`, `multiclass_metrics` and
`sampling_strategies` for the practical list; `reservoir_sampling`, `matrix_factorization` and
`streaming_weighted_mean` for the extras.

---

## Phase 1: Foundations and the transformer

1. [ ] **tinygrad leg** in [tinygrad_leg.md](tinygrad_leg.md): 16 checkpoints from tinygrad's first
   commit to a transformer training in stackgrad-v2, on numpy and OpenCL. Karpathy's makemore
   parts 1-4 and *Let's build GPT* sit inside it. CS336 lectures 1-3 run in parallel. The leg
   has a guardrail so it can't turn into an endless project (see its file).
2. [ ] Karpathy, *Let's build the GPT Tokenizer* ([Zero to Hero](https://karpathy.ai/zero-to-hero.html)).
3. [ ] [Tensor Puzzles](https://github.com/srush/Tensor-Puzzles): the bridge from your numpy
   framework to fluent PyTorch.
4. [ ] **PyTorch drill set**, written without docs and with AI off, then repeated in monthly mocks:
   custom `Dataset`/`DataLoader`; training loop (forward, loss, backward, update); evaluation
   loop (`no_grad`, eval mode, metrics); gradient accumulation; gradient clipping; checkpoint
   save and load; learning-rate scheduler; custom loss function; mixed precision (AMP);
   debugging a NaN loss. Then sit the 60-minute mock in AIMLInterviews'
   `src/MLC/pytorch-ml-coding.md`, timed, before reading its reference answers.
   TorchLeet, first: `custom-autograd`, a Learned-SiLU `torch.autograd.Function` that connects
   your stackgrad `Function` to PyTorch's. Then as prompts for the set: `custom-dataset`,
   `save-model`, `custom-loss`, `cuda-amp`, `preloaded-dataset`, `streaming-dataset`,
   `buffered-loading`.
5. [ ] **CNNs in PyTorch:** a basic CNN classifier, then a small ResNet, on CIFAR-10. Then
   fine-tune a pretrained ResNet (transfer learning). TorchLeet: `cnn`, `cnn-param-init`,
   `cnn-scratch`. Drills from the CV section of
   [MLQuestions](https://github.com/andrewekhalel/MLQuestions): `nms` (non-max suppression, as
   efficient as you can make it) and `receptive_field` (a 1-D CNN's receptive field from its
   strides and kernel sizes).
6. [ ] **CS336 A1** in PyTorch, as designed: BPE tokenizer, transformer LM, AdamW, training on
   TinyStories ([assignment](https://github.com/stanford-cs336/assignment1-basics)). Read with
   it: the [CS224N self-attention notes](https://web.stanford.edu/class/cs224n/readings/cs224n-self-attention-transformers-2023_draft.pdf),
   [The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/),
   [Life of a Token](https://www.aleksagordic.com/blog/transformer),
   [Alisa's LLM notes](https://alisawuffles.notion.site/alisa-s-book-of-llms) and, before you
   write A1's RoPE, Raschka's
   [Understanding positional embeddings](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings).
7. [ ] Karpathy, *Let's reproduce GPT-2 (124M)* on bqa3.
8. [ ] **ViT** in stackgrad-v2: load pretrained weights and classify images
   ([paper](https://arxiv.org/abs/2010.11929)). **CLIP** in PyTorch: contrastive loss and
   zero-shot classification ([paper](https://arxiv.org/abs/2103.00020)).

Interview checks before leaving the phase:
- Implement a transformer from a blank file in PyTorch, timed, AI off. Then debug one Claude
  breaks on purpose.
- MLP forward and backward, and single-head attention backward, in numpy from a blank file.
- CNNs: convolution, kernels, padding, stride, dilation, pooling; receptive fields and how they
  grow through a network; parameter counts; ResNet and why residual connections help
  optimization; BatchNorm in train versus eval mode; transfer learning and fine-tuning; why a
  CNN has different inductive biases from a ViT.
- CV rapid-fire from MLQuestions' CV section. Your work pitch is a CV system, so interviewers
  will dig here: convolution on grayscale versus RGB input; why convolutions instead of fully
  connected layers; what makes a CNN translation-invariant; why classifiers use max-pooling;
  why stacks of 3x3 kernels beat a few large ones; why segmentation nets use an
  encoder-decoder; fitting a plane to noisy points with outliers (RANSAC). Answer first, then
  check against its README.
- Training fundamentals: Xavier and He initialization; vanishing and exploding gradients;
  activation functions and their derivatives; dropout and weight decay; BatchNorm vs LayerNorm
  vs RMSNorm; SGD, momentum, Adam and AdamW; learning-rate schedules and warmup; gradient
  clipping. Mixed precision and numerical stability follow in Phase 2.
- Rapid-fire: positional encodings (sinusoidal, learned, RoPE, relative; Raschka's article is the
  reference), tokenization.
- Drills: `softmax_cross_entropy` after tinygrad checkpoint 2, the feedforward-backprop notebook
  after checkpoint 3, `conv2d` after checkpoint 5, `scaled_dot_product_attention`,
  `causal_attention_mask`, `sinusoidal_position_encoding` and `padded_batches` after checkpoint
  15, `byte_pair_encoding` and `tfidf` after the tokenizer video, `contrastive_loss` with CLIP.

## Phase 2: Efficiency and scale

1. [ ] Reiner Pope, [Chip design from the bottom up](https://www.youtube.com/watch?v=oIk3R-sMX5o).
   Fluency check: redo its arithmetic on paper from memory and explain it back to Claude.
2. [ ] CS336 lecture 5 (GPUs) and lecture 6 (kernels, Triton).
3. [ ] **CS336 A2** on bqa3: profiling, FlashAttention2 in Triton, DDP and optimizer sharding over
   gloo CPU processes ([assignment](https://github.com/stanford-cs336/assignment2-systems)).
   Read with it: [FlashAttention](https://arxiv.org/abs/2205.14135) and
   [FlashAttention 1-4](https://arxiv.org/pdf/2603.05451). TorchLeet: `triton-fused-softmax` as
   the warm-up before FlashAttention-2, `data-parallel-loading` alongside DDP.
4. [ ] CS336 lectures 7-8 (parallelism) with
   [How to Scale Your Model](https://jax-ml.github.io/scaling-book/), mandatory: do its exercises
   by hand. JAX is conditional: work through
   [Thinking in JAX](https://docs.jax.dev/en/latest/notebooks/thinking_in_jax.html) when a target
   team uses JAX or a research goal needs it. PyTorch stays your interview language.
5. [ ] CS336 lectures 9 and 11 (scaling laws), then Vlad Feinberg's
   [pretraining lecture](https://vladfeinberg.com/2025/04/24/gemini-flash-pretraining.html).
6. [ ] CS336 lecture 4 (mixture of experts) with [DeepSeek-V2](https://arxiv.org/abs/2405.04434)
   (MLA and MoE) and the [DeepSeek-V3 report](https://arxiv.org/abs/2412.19437). MoE stays at
   understanding depth: routing, top-k expert selection, load balancing and auxiliary losses,
   expert capacity, communication overhead, dense versus sparse compute. The only MoE code is a
   toy top-k router with a load-balancing loss in PyTorch. No MoE framework. TorchLeet's
   `mixture-of-experts` is that toy.
7. [ ] **Scaling-law sweep** (Vlad's self-test), in PyTorch on bqa3: train a small dense
   transformer at several sizes and fit a Chinchilla-style law.
8. [ ] CS336 lectures 12-14 (evaluation, data), lectures only.

Interview checks: roofline reasoning (FLOPs versus bytes moved) for a matmul and for attention,
mixed precision and float formats, gradient checkpointing and accumulation, the parallelism
types behind "5D parallelism", Chinchilla's compute-optimal rule. TorchLeet:
`gradient-checkpointing`.

## Phase 3: Inference

1. [ ] Reiner Pope, [How GPT, Claude, and Gemini are actually trained and served](https://www.youtube.com/watch?v=xmkSf5IS-zw).
   Fluency check: re-derive its numbers on paper from memory (rooflines, KV cache bytes, the
   batch size where decode turns compute-bound) and explain them back to Claude. Rewatch after
   this phase and redo the check.
2. [ ] CS336 lecture 10 (inference).
3. [ ] **Build in stackgrad-v2:** load Qwen3-0.6B from safetensors (header parse, name mapping, RoPE,
   grouped-query attention, RMSNorm) and match a reference forward pass. Then add a KV cache;
   sampling (greedy, temperature, top-k, top-p); speculative decoding; int8 weight quantization.
   Measure tok/s at each step.
4. [ ] **Redo in PyTorch** from a blank file: causal attention with GQA and RoPE, the KV cache, and
   top-p sampling. Interviews run in Colab and PyTorch. TorchLeet: `grouped-query-attention`,
   `sliding-window-attention`, `speculative-decoding`.
5. [ ] Paged attention and continuous batching: read, draw the block tables, write a toy scheduler.
   Read first: [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) ch. 17 "Free Space Management"
   and ch. 18 "Introduction to Paging". PagedAttention applies OS paging to the KV cache, and
   fragmentation is the problem it solves. TorchLeet's `continuous-batching` is the scheduler's
   spec.
6. [ ] **Diagnose a real server:** run vLLM with Qwen3-0.6B on bqa3, load-test it at several
   concurrency levels, and record time to first token, inter-token latency, throughput, P50 and
   P95 latency, GPU memory and KV-cache utilization. Explain where the bottleneck is and how
   you would fix it. Read first: Google's [SRE book](https://sre.google/sre-book/table-of-contents/)
   ch. 4 "Service Level Objectives" (why you track percentiles, not the mean) and ch. 6
   "Monitoring Distributed Systems" (latency, traffic, errors, saturation).
7. [ ] Watch and read: the [LLM inference playlist](https://www.youtube.com/playlist?app=desktop&list=PLqO45Dg1pMhlDBZTMqVL2GU-14xYip2y2),
   the [speculative decoding notes](https://neurips2026-speculative-decoding.vercel.app/).

Interview checks, KV cache as the template for every topic:
- Implement it from scratch.
- Calculate its memory per token for a given model.
- Debug a cache with wrong positional indexing.
- Explain why autoregressive decoding benefits from caching.
- Explain how GQA changes the memory requirement.
- Discuss its limits at high concurrency.
- Drills: `kv_cache` and `top_k_top_p_sampling`, the two problems AIMLInterviews tags with
  Anthropic and OpenAI. Do them in numpy, then again in PyTorch.

Also: why decode is bandwidth-bound; what each sampling knob does to the distribution; the
speculative decoding acceptance rule; prefill versus decode latency; time to first token and
inter-token latency; throughput versus latency; batch size and concurrency; P50/P95 latency;
memory and KV-cache utilization; queueing and scheduling overhead.

## Phase 4: Post-training and fine-tuning

1. [ ] CS336 lectures 15-17 (alignment: SFT, RLHF, DPO, RL). Read with them Alisa's picks:
   [policy gradient for LMs](https://ivison.id.au/2026/02/09/policy-gradient.html) and
   [GRPO guide](https://gitlostmurali.com/blog/grpo-intro), then the
   [DeepSeek-R1 report](https://arxiv.org/abs/2501.12948).
2. [ ] **SFT by hand:** Raschka, *Build a Large Language Model* (`~/Desktop/books`), ch. 7
   "Fine-tuning to follow instructions": instruction formatting, padding, and masking the
   prompt out of the loss. Write yours in PyTorch before reading his.
3. [ ] **LoRA** in PyTorch on Qwen3-0.6B, written by hand (Raschka's appendix E repeats his LoRA
   post below, so read one of the two): [LoRA](https://arxiv.org/abs/2106.09685),
   [QLoRA](https://arxiv.org/abs/2305.14314), Raschka's posts
   ([fine-tuning](https://magazine.sebastianraschka.com/p/finetuning-large-language-models),
   [single GPU](https://sebastianraschka.com/blog/2023/llm-grad-accumulation.html),
   [adapters](https://sebastianraschka.com/blog/2023/llm-finetuning-llama-adapter.html),
   [LoRA](https://sebastianraschka.com/blog/2023/llm-finetuning-lora.html),
   [pretrained transformers](https://magazine.sebastianraschka.com/p/using-and-finetuning-pretrained-transformers)),
   then the Unsloth and Hugging Face PEFT docs.
4. [ ] **Project:** imitate the [qed-nano](https://huggingface.co/spaces/lm-provers/qed-nano-blogpost)
   case study.
5. [ ] *LLM Fine-Tuning Interview Handbook 2026* (`~/Desktop/books`): cover each chapter's Q&A and
   answer before reading.

Interview checks: PPO vs GRPO, the DPO loss and where it comes from, LoRA's parameter count and
why it works, SFT data formatting and loss masking. Drills: `lora_linear`, `dpo_loss`.
TorchLeet: `ppo-rlhf` then `grpo`, the hands-on RL behind "PPO vs GRPO". Optional:
`knowledge-distillation`.

## Phase 5: Applied ML/AI engineering

1. [ ] **RAG:** [Fowler's GenAI patterns](https://martinfowler.com/articles/gen-ai-patterns/#PuttingTogetherARealisticRag),
   [production RAG](https://arpitbhayani.me/blogs/rag-production),
   [Microsoft's RAG design and evaluation guide](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide),
   the [CampusX RAG course](https://learnwith.campusx.in/s/courses/69d8037290a183fe36833265/take)
   and the [LLM evals playlist](https://www.youtube.com/playlist?list=PLEneLIDJFpcA).
   Optional chapters: *Hands-On LLMs* ch. 8 (semantic search and RAG) and ch. 10 (embedding
   models); *AI Engineering* ch. 3-4 (evaluation). Drill: `rag_retrieval` (exact cosine top-k).
2. [ ] **Agents, built before read:** [build an agent in 300 lines](https://ghuntley.com/agent/), then
   [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents),
   [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system),
   [OpenAI's practical guide](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf),
   the [Agentic AI interview course](https://learn.manifoldailearning.com/services/agentic-interview).
   Then the six drills in AIMLInterviews' `problems/agentic_ai/`: bounded agent loop,
   permission-aware tool registry, JSON tool-argument validation, planner/executor, retry with
   idempotency, sliding-window memory.
3. [ ] **Project: PI agent**, from the [Tau source](https://github.com/huggingface/tau) and its
   [architecture doc](https://twotimespi.dev/internals/architecture/). Serve it with what you
   learn in *FastAPI for AI Engineers* (`~/Desktop/books`).
4. [ ] **AI engineering basics**, practical depth, applied to your PI agent server where possible:
   - Python concurrency: [threading](https://realpython.com/intro-to-python-threading/),
     [asyncio](https://realpython.com/async-io-python/), multiprocessing.
   - APIs and request/response handling (*FastAPI for AI Engineers*).
   - SQL joins, aggregation and window functions
     ([SQL revision](https://www.youtube.com/watch?v=rf57kE3HJD0&list=PLJf-Umv9fV2O3RyomJhiri_dRcrtgifvC&index=31)).
   - Docker fundamentals ([Docker guide](https://freedium-mirror.cfd/https://medium.com/devlink-tips/the-only-docker-guide-youll-ever-need-beginner-to-expert-35eeedeac4e8)).
   - Caching and queues ([system design primer](https://medium.com/@shivambhadani_/system-design-for-beginners-everything-you-need-in-one-article-c74eb702540b)).
   - Model serving and monitoring; logging, metrics and tracing; model versioning and rollback;
     data and model drift. Read *Designing ML Systems* (Huyen) on deployment, distribution shift
     and monitoring, and continual learning, then add logs, metrics and traces to the PI agent
     server. Reuse the SRE book's ch. 6 from Phase 3 for what to alert on.
5. [ ] **ML system design track:** *Machine Learning System Design Interview* (Aminian and Xu), one
   design a week, answered out loud to Claude first, then compared with the book. Answer in the
   order of AIMLInterviews' 9-step template (`src/MLSD/mlsd-template.md`). Its worked designs in
   `src/MLSD/` (ads ranking, newsfeed, search, typeahead, video, event and game
   recommendations, people you may know, harmful content, image and video search, object
   detection) and the GenAI/LLM system questions in `ml-system-design.md` extend the practice
   set past the book. Optional reference: the rest of *Designing ML Systems*.

## Phase 6: Generative vision

Intuition depth, per Silvia's advice for non-researchers.
1. [ ] VAE and its ELBO ([paper](https://arxiv.org/abs/1312.6114)), implemented small in PyTorch.
2. [ ] DDPM ([paper](https://arxiv.org/abs/2006.11239)) with a small UNet on MNIST, plus
   classifier-free guidance.

Interview checks: derive the ELBO, the DDPM forward process and training objective, what
classifier-free guidance changes at sampling time. Drill: `classifier_free_guidance`.
TorchLeet: `ddpm`, `ddim-cfg`.

## Pre-apply block

Start when you decide to apply.
- Mock loop with Claude: ML coding (AI off, timed: transformer from a blank file, attention
  backward, a training loop to debug), rapid-fire across the whole topic checklist, ML system
  design, a math round.
- Project pitch: a 5-minute deep-dive on two projects, one from work and one from this plan,
  pressure-tested by Claude.
- Research opinions: a short written take on where 3-4 areas are heading, defended in a mock.
- Targeted prep per company and per interview.
- Read before applying: [Alisa's job search](https://alisawuffles.github.io/blog/job-search/),
  [Silvia's guide](https://silviasapora.github.io/blog/ml-interviews.html),
  [How to land a frontier lab job](https://vladfeinberg.com/2026/05/10/how-to-land-a-job-at-a-frontier-lab.html).
  Log every question you get on your [interview page](https://samitmohan.in/interviews).

## Optional

- **CS336 A5** on bqa3: SFT and GRPO for math reasoning
  ([assignment](https://github.com/stanford-cs336/assignment5-alignment)). Measure whether its
  model fits in 24 GB first.
- [nanochat](https://github.com/karpathy/nanochat): read and run it end to end.
- Scaling-law papers: [Kaplan et al.](https://arxiv.org/abs/2001.08361),
  [Chinchilla](https://arxiv.org/abs/2203.15556).
- Stable Diffusion inference with your own sampling loop.
- [GPipe](https://arxiv.org/abs/1811.06965).
- [Hands-on modern RL](https://walkinglabs.github.io/hands-on-modern-rl/en/chapter01_cartpole/principles)
  (CartPole), if A5's RL leaves gaps.
- Read the old stackgrad (`~/personal/minitorch`) end to end after Phase 5, and match each module
  to what you built.

## Cut

Dropped from v1: Drepper's *cpumemory*, *CUDA for Deep Learning*, ThunderKittens; Kubernetes and
the backend-from-first-principles playlist (the rest of the Ops block returns in Phase 5 at
practical depth); the LangChain/LangGraph
week; Looped Transformer; the Build DeepSeek playlist; tinyserve; 100 days of inference; the
inference questions PDF; Alammar's agents guide and the agents-under-the-hood video; InstructGPT,
DPO and Constitutional AI papers (CS336 lectures 15-17 cover them); Ilya's 30 papers; the VLM
book; RAG for company; all blog posts; Deep-ML; makemore part 5; CS336 A3 and A4; SAM and
Whisper. Books not used: *Build a LLM from Scratch* apart from ch. 7 (the rest overlaps CS336 A1),
*Designing Data-Intensive Applications*, *An Illustrated Guide to AI Agents*. From the
[engineering shelf](https://layoffsandhires.com/engineering): *CS:APP*, *System Design
Interview* (general backend design; pick it up only if a target company runs that round),
*Computer Networking*, *Building Microservices*, *Docker Deep Dive*, *Kubernetes: Up & Running*,
*Terraform: Up & Running*. From TorchLeet: every problem AIMLInterviews or CS336 A1 already
covers; RNN, LSTM, seq2seq, GAN; Mamba, Swin, MAE; GradCAM and SHAP; TensorBoard, augmentation,
the anomaly autoencoder; FSDP, ring attention, its FlashAttention-2, the inference engine; GPTQ;
its MCP tutor and `torchleet` pip checker. From MLQuestions: everything outside its CV section,
and within it image retrieval, image registration, 3D reconstruction and RCNN, unless your work
pitch touches them. From AIMLInterviews: the DSA
page, the behavioral chapter, `genai-resources.md` (paid Educative links) and its MCP tutor.

Left out by choice, with the evidence noted: LeetCode-style DSA and multi-part practical coding.
Product-company loops still ask LeetCode, and frontier labs ask multi-part practical coding
problems. Your Neetcode150 repo is the fallback if a target company needs it.
