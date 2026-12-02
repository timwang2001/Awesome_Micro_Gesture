# Awesome Micro-Gesture [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Official companion to *Micro-gesture Recognition: A Comprehensive Survey of Datasets, Methods, and Challenges*. This repository tracks datasets, methods, and challenges for micro-gesture and micro-action recognition.

> **[Taorui Wang](https://scholar.google.com/citations?user=k1fJCkIAAAAJ&hl=zh-CN)**<sup>1,2&#42;</sup>, **Xun Lin**<sup>2&#42;</sup>, [Yong Xu](https://homepage.hit.edu.cn/xuyong)<sup>1,†</sup>, Qilang Ye<sup>3,4</sup>, [Dan Guo](https://faculty.hfut.edu.cn/gd/en/index.htm)<sup>5</sup>, [Sergio Escalera](https://sergioescalera.com/)<sup>6</sup>, [Ghada Khoriba](https://nu.edu.eg/academic-staff/dr-ghada-khoriba)<sup>7</sup>, [Zitong Yu](https://zitong-yu.github.io/yzt/)<sup>2,†</sup>
>
> <sup>1</sup> Harbin Institute of Technology, Shenzhen, China ·
> <sup>2</sup> Great Bay University, China ·
> <sup>3</sup> Nankai University, China ·
> <sup>4</sup> Zhongguancun Academy, China ·
> <sup>5</sup> Hefei University of Technology, China ·
> <sup>6</sup> Universitat de Barcelona and Computer Vision Center, Spain ·
> <sup>7</sup> Center for Informatics Science (CIS), School of Information Technology and Computer Science, Nile University, Egypt
>
> \* Equal contribution. † Corresponding authors.

**[Project website](https://timwang2001.github.io/Awesome_Micro_Gesture/)** · **[Journal article](https://link.springer.com/article/10.1007/s11633-025-1629-x)** · **[Publisher PDF](https://www.mi-research.net/article/exportPdf?id=653b8669-5c9b-408e-bc60-265c0aa57df4&language=en)**

![Comparison of gestures and micro-gestures](image/comparison.png)

## 📢 News

> [!IMPORTANT]
> **2026-04-21 · Table 1 correction**
>
> The correct MA-52 sample count is **22,422**. See the [official MA-52 dataset](https://huggingface.co/datasets/kunli-cs/MA-52).

- **2026-04-08** · The survey was published online in *Machine Intelligence Research*, 23(2), 308–330. [Journal article](https://link.springer.com/article/10.1007/s11633-025-1629-x)
- **2025-07-23** · This companion repository launched.

## Timeline of MGR Method Evolution

![Timeline of micro-gesture recognition methods from the survey](image/MGs_trend.png)

## 💎Datasets constructed for MGR

These datasets cover micro-gesture and micro-action recognition, temporal detection, and related affective tasks. The date records the first public paper release when known, including a preprint where available.

| Date | Institute | Paper | Publication | Resources |
| --- | --- | --- | --- | --- |
| 2026/06 | HFUT, USTC | [MMA-82 · A New Multi-Domain Benchmark for Micro-Action Recognition and Detection](https://arxiv.org/abs/2606.14096) | arXiv | [Project](https://lpynow.github.io/MMA-82-AIM/), [Data](https://huggingface.co/datasets/lpynow/MMA-82) |
| 2026/03 | UAEU | [MA-Bench: Towards Fine-grained Micro-Action Understanding](https://arxiv.org/abs/2603.26586) | CVPR 2026 | [Project](https://ma-bench.github.io/) |
| 2026/02 | Univ. of Oulu | [iMiGUE-Speech: A Spontaneous Speech Dataset for Affective Analysis](https://arxiv.org/abs/2602.21464) | Speech Prosody 2026 | [Proceedings](https://www.isca-archive.org/speechprosody_2026/kakouros26_speechprosody.html), [Data](https://github.com/CV-AC/imigue-speech) |
| 2025/04 | LUT | [DEEMO: De-identity Multimodal Emotion Recognition and Reasoning](https://arxiv.org/abs/2504.19549) | arXiv | - |
| 2024/07 | HFUT | [MMA-52 · MMAD: Multi-label Micro-Action Detection in Videos](https://arxiv.org/abs/2407.05311) | ICCV 2025 | [Proceedings](https://openaccess.thecvf.com/content/ICCV2025/html/Li_MMAD_Multi-label_Micro-Action_Detection_in_Videos_ICCV_2025_paper.html), [Data](https://huggingface.co/datasets/kunli-cs/MMA-52) |
| 2024/05 | LUT | [EALD-MLLM: Emotion Analysis in Long-sequential and De-identity Videos with Multi-modal Large Language Model](https://arxiv.org/abs/2405.00574) | arXiv | - |
| 2024/03 | HFUT | [MA-52 · Benchmarking Micro-action Recognition: Dataset, Methods, and Applications](https://arxiv.org/abs/2403.05234) | IEEE TCSVT | [Data](https://huggingface.co/datasets/kunli-cs/MA-52), [Code](https://github.com/VUT-HFUT/Micro-Action) |
| 2023/02 | Univ. of Oulu | [SMG: A Micro-gesture Dataset Towards Spontaneous Body Gestures for Emotional Stress State Analysis](https://link.springer.com/article/10.1007/s11263-023-01761-6) | IJCV | [GitHub](https://github.com/mikecheninoulu/SMG) |
| 2021/06 | TJU | [iMiGUE: An Identity-free Video Dataset for Micro-Gesture Understanding and Emotion Analysis](https://arxiv.org/abs/2107.00285) | CVPR 2021 | [Proceedings](https://openaccess.thecvf.com/content/CVPR2021/html/Liu_iMiGUE_An_Identity-Free_Video_Dataset_for_Micro-Gesture_Understanding_and_Emotion_CVPR_2021_paper.html), [GitHub](https://github.com/linuxsino/iMiGUE) |
| 2019/05 | Univ. of Oulu | [Analyze Spontaneous Gestures for Emotional Stress State Recognition: A Micro-gesture Dataset and Analysis with Deep Learning](https://ieeexplore.ieee.org/abstract/document/8756513) | FG 2019 | - |

## 🔨Methods

Representative methods for micro-gesture and micro-action recognition, temporal localization, and related affective understanding. Entries are sorted by the first public release month.

| Date | Institute | Paper | Publication | Resources |
| --- | --- | --- | --- | --- |
| 2026/10 | TUM, Univ. of Tübingen | [PRIMA: Pose Refined Inductive Motion Adapter for Zero Shot Social Bodily Behavior Recognition](https://arxiv.org/abs/2610.25482) | ACM MM 2026 | [Publication](https://mcml.ai/publications/dbf%2B26a/) |
| 2026/09 | USTC, Unisound | [SoftRerank: Hierarchical Soft Fusion with Candidate-Label Reranking for Long-Tailed Micro-Action Recognition](https://arxiv.org/abs/2609.08221) | ACM MM 2026 (MAC) | - |
| 2026/08 | Wuhan Univ. | [Recognition-Conditioned Reasoning: A Training-Free Multimodal-LLM Pipeline for Fine-Grained Micro-Action Understanding](https://arxiv.org/abs/2608.21022) | ACM MM 2026 (MAC) | - |
| 2026/08 | Univ. of Oulu, PKU | [Zero-MELO: Test-Time Evidence Calibration with Multimodal LLMs for Zero-Shot Micro-Gesture Recognition](https://arxiv.org/abs/2608.14854) | ACM MM 2026 | - |
| 2026/08 | HIT Shenzhen, GBU | [SwinT-Enhanced Class-Wise Fusion for Micro-gesture Classification](https://link.springer.com/chapter/10.1007/978-981-92-4529-1_3) | EI-MiGA@IJCAI 2026 | - |
| 2026/07 | HIT Shenzhen, GBU | [GMoT: Gated Motion-Aware Tokenization for Fine-Grained Micro-Gesture Video Reasoning with Multimodal LLMs](https://arxiv.org/abs/2607.16322) | ACM MM 2026 | [Code](https://github.com/timwang2001/GMoT) |
| 2026/06 | HFUT | [A Multi-Modal Framework with Cross-Subject Pseudo-Labeling and Semantic Alignment for Micro-Gesture Recognition](https://arxiv.org/abs/2606.13030) | EI-MiGA@IJCAI 2026 | [Proceedings](https://link.springer.com/chapter/10.1007/978-981-92-4529-1_5) |
| 2026/06 | HFUT | [Motion Reinforces Appearance: RGB-Skeleton Gated Residual Fusion for Micro-Gesture Online Recognition](https://arxiv.org/abs/2606.11645) | EI-MiGA@IJCAI 2026 | [Proceedings](https://link.springer.com/chapter/10.1007/978-981-92-4529-1_7) |
| 2026/06 | HFUT | [Self-supervised Learning Matters: A Simple Ensemble Solution for Micro-Gesture Recognition](https://arxiv.org/abs/2606.09261) | EI-MiGA@IJCAI 2026 | [Proceedings](https://link.springer.com/chapter/10.1007/978-981-92-4529-1_2) |
| 2026/06 | HFUT | [Spatial-Temporal Decoupled Adapter for Micro-gesture Online Recognition](https://arxiv.org/abs/2606.07355) | EI-MiGA@IJCAI 2026 | [Proceedings](https://link.springer.com/chapter/10.1007/978-981-92-4529-1_6) |
| 2026/04 | CHOP, Univ. of Pennsylvania | [Micro-DualNet: Dual-Path Spatio-Temporal Network for Micro-Action Recognition](https://arxiv.org/abs/2604.21011) | FG 2026 | [Project](https://compsygroup.github.io/micro-dual-net/) |
| 2026/03 | Inria | [B-MoE: A Body-Part-Aware Mixture-of-Experts "All Parts Matter" Approach to Micro-Action Recognition](https://arxiv.org/abs/2603.24245) | arXiv | - |
| 2026/03 | NUPT | [FG-SGL: Fine-Grained Semantic Guidance Learning via Motion Process Decomposition for Micro-Gesture Recognition](https://arxiv.org/abs/2603.16269) | arXiv | - |
| 2026/01 | NUPT | [Adaptive Spatiotemporal Graph Network with Cross-Stream Interaction for Micro-Gesture Recognition](https://ieeexplore.ieee.org/abstract/document/11399839) | ICCECE | - |
| 2025/10 | LUT | [MSF-Mamba: Motion-aware State Fusion Mamba for Efficient Micro-Gesture Recognition](https://arxiv.org/abs/2510.10478) | IEEE TMM | - |
| 2025/07 | NPU | [Hybrid-supervised Hypergraph-enhanced Transformer for Micro-gesture Based Emotion Recognition](https://arxiv.org/abs/2507.14867) | arXiv | - |
| 2025/07 | HFUT | [Online Micro-gesture Recognition Using Data Augmentation and Spatial-Temporal Attention](https://arxiv.org/abs/2507.09512) | MiGA@IJCAI | - |
| 2025/07 | HFUT, VUT | [MM-Gesture: Towards Precise Micro-Gesture Recognition through Multimodal Fusion](https://arxiv.org/abs/2507.08344) | MiGA@IJCAI | [Code](https://github.com/momiji-bit/MM-Gesture) |
| 2025/06 | Goertek | [DCSNN: An Efficient and High-speed sEMG-based Transient-state Micro-gesture Recognition Method on Wearable Devices](https://dl.acm.org/doi/10.1145/3729494) | PACM IMWUT | - |
| 2025/06 | HFUT | [Towards Fine-Grained Emotion Understanding via Skeleton-Based Micro-Gesture Recognition](https://arxiv.org/abs/2506.12848) | MiGA@IJCAI | [Code](https://github.com/EGO-False-Sleep/Miga25_track1) |
| 2025/06 | Cyrion Labs | [CLIP-MG: Guiding Semantic Attention with Skeletal Pose Features and RGB Data for Micro-Gesture Recognition on the iMiGUE Dataset](https://arxiv.org/abs/2506.16385) | arXiv | - |
| 2025/05 | LUT | [Micro-gesture recognition using Mamba](https://lutpub.lut.fi/handle/10024/170090) | LUT thesis | - |
| 2025/02 | HFUT | [Prototypical Calibrating Ambiguous Samples for Micro-Action Recognition](https://ojs.aaai.org/index.php/AAAI/article/view/32509) | AAAI | [Code](https://github.com/kunli-cs/pcan) |
| 2024/08 | HFUT | [Prototype Learning for Micro-gesture Classification](https://arxiv.org/abs/2408.03097) | MiGA@IJCAI | - |
| 2024/08 | BUAA | [BeyondVision: An EMG-driven Micro Hand Gesture Recognition Based on Dynamic Segmentation](https://ijcai.org/proceedings/2024/668) | IJCAI 2024 | [Code](https://github.com/NobarriersTech/NoBarriers) |
| 2024/07 | Univ. of Oulu | [Naive Data Augmentation Might Be Toxic: Data-Prior Guided Self-Supervised Representation Learning for Micro-Gesture Recognition](https://ieeexplore.ieee.org/document/10581907) | FG | - |
| 2024/07 | HFUT | [Micro-gesture Online Recognition using Learnable Query Points](https://arxiv.org/abs/2407.04490) | MiGA@IJCAI | - |
| 2024/05 | LUT | [Identity-free Artificial Emotional Intelligence via Micro-Gesture Understanding](https://arxiv.org/abs/2405.13206) | arXiv | - |
| 2024/05 | LUT | [Enhancing Micro Gesture Recognition for Emotion Understanding via Context-Aware Visual-Text Contrastive Learning](https://arxiv.org/abs/2405.01885) | arXiv | - |
| 2023/07 | HFUT | [Joint Skeletal and Semantic Embedding Loss for Micro-gesture Classification](https://arxiv.org/abs/2307.10624) | arXiv | - |
| 2023/02 | Univ. of Oulu | [SMG: A Micro-gesture Dataset Towards Spontaneous Body Gestures for Emotional Stress State Analysis](https://link.springer.com/article/10.1007/s11263-023-01761-6) | IJCV | [GitHub](https://github.com/mikecheninoulu/SMG) |
| 2022/12 | TJU | [CdCLR: Clip-Driven Contrastive Learning for Skeleton-Based Action Recognition](https://ieeexplore.ieee.org/document/10008837) | VCIP | - |
| 2022/08 | Univ. of Oulu | [Efficient Dense-Graph Convolutional Network with Inductive Prior Augmentations for Unsupervised Micro-gesture Recognition](https://ieeexplore.ieee.org/document/9956565) | ICPR | - |
| 2021/06 | TJU | [iMiGUE: An Identity-free Video Dataset for Micro-Gesture Understanding and Emotion Analysis](https://arxiv.org/abs/2107.00285) | CVPR 2021 | [GitHub](https://github.com/linuxsino/iMiGUE) |

## Challenges

- **MiGA 2026 at IJCAI** covers micro-gesture classification, online recognition, and few-shot hidden emotion recognition. [Challenge site](https://ei-miga.github.io/) · [Proceedings](https://link.springer.com/book/10.1007/978-981-92-4529-1)
- **MAC 2026 at ACM Multimedia** covers micro-action recognition, multi-label temporal detection, and fine-grained understanding. [Challenge site](https://sites.google.com/view/micro-action) · [Challenge report](https://arxiv.org/abs/2607.16284)

## ♥️Contributing

Open an [issue](https://github.com/timwang2001/Awesome_Micro_Gesture/issues) or submit a pull request to add a resource or correct an entry. Use the existing table columns and link to the paper and any official code, data, or project page.

The [weekly arXiv workflow](https://github.com/timwang2001/Awesome_Micro_Gesture/actions/workflows/update_arxiv.yml) searches arXiv records registered with DataCite and lists new candidates in its run summary. When candidates are found, it attaches a patch for review.

The website is rebuilt from the tables in this README. Run `python3 scripts/build_site.py` to generate a local copy in `_site/`.

## 🗒️Citation

```bibtex
@article{MIR-2025-09-543,
  author  = {Wang, Taorui and Lin, Xun and Xu, Yong and Ye, Qilang and Guo, Dan and Escalera, Sergio and Khoriba, Ghada and Yu, Zitong},
  title   = {Micro-gesture Recognition: A Comprehensive Survey of Datasets, Methods, and Challenges},
  journal = {Machine Intelligence Research},
  year    = {2026},
  volume  = {23},
  number  = {2},
  pages   = {308--330},
  doi     = {10.1007/s11633-025-1629-x},
  url     = {https://link.springer.com/article/10.1007/s11633-025-1629-x}
}
```
