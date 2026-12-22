---
title: "Software & Libraries"
weight: 5
---

## General-purpose DAS libraries

- [DASCore](https://github.com/DASDAE/dascore) - Tools for DAS input/output, processing and plotting.
- [Xdas](https://github.com/xdas-dev/xdas) - Library for labelled arrays and larger-than-memory DAS processing.
- [DASPy](https://github.com/HMZ-03/DASPy) - DAS seismology toolbox covering filtering, denoising and wavefield decomposition.

## Data management & conversion

- [das-convert](https://git.pyrocko.org/pyrocko/das-convert) - Convert and downsample DAS recordings to conventional seismic formats.
- [dastools](https://git.gfz-potsdam.de/geofon/dastools) - Read, manipulate, convert and serve DAS waveforms.
- [h5py](https://www.h5py.org/) - Python interface for HDF5 data.
- [segyio](https://github.com/equinor/segyio) - Read and write SEG-Y and Seismic Unix data.

## Signal processing

- [distpy](https://github.com/Schlumberger/distpy) - Develop parallel, scalable DAS processing workflows.
- [lightguide](https://github.com/pyrocko/lightguide) - DAS filtering, denoising and modelling integrated with Pyrocko.

## Machine learning

- [MLDAS](https://github.com/DAS-RCN/mldas) - Analyse DAS data and train machine learning models.
- [jDAS](https://github.com/martijnende/jDAS) - Self-supervised DAS denoising leveraging signal coherence.
- [PhaseNet-DAS](https://ai4eps.github.io/EQNet/phasenet_das/) - Semi-supervised P- and S-wave picking for DAS recordings.
- [DAS-SPP](https://github.com/mirianacorsaro/DAS-SPP) - Transformer-U-Net architecture for DAS seismic phase picking.
- [DenoiseDAS](https://github.com/Denolle-Lab/Shi_etal_2023_denoiseDAS) - DAS denoising, phase picking and earthquake association workflow.
- [EQNet](https://github.com/AI4EPS/EQNet) - Neural network framework including PhaseNet-DAS and related seismic picking models.
- [DeepSubDAS](https://seisbench.readthedocs.io/en/stable/pages/documentation/models/das_models.html#deepsubdas) - Submarine DAS phase picker implemented in SeisBench.

## Visualisation

- [Snuffler (Pyrocko)](https://pyrocko.org/docs/current/apps/snuffler/tutorial.html) - Interactive multichannel seismic waveform browser.

## Numerical modelling

- [Pyrocko-GF](https://pyrocko.org/docs/current/topics/pyrocko-gf.html) - Green's function-based modelling, with synthetic DAS strain and strain-rate via Lightguide.

## Complementary seismology

- [ObsPy](https://github.com/obspy/obspy) - Seismic waveform processing, response correction and data access.
- [PhaseNet](https://github.com/AI4EPS/PhaseNet) - Neural network for P- and S-wave arrival picking.
- [PyOcto](https://github.com/yetinam/pyocto) - High-throughput seismic phase association.
- [GaMMA](https://github.com/AI4EPS/GaMMA) - Bayesian Gaussian mixture modelling for earthquake phase association.
- [PySeis](https://github.com/n1az/pyseis) - Environmental seismology data analysis and visualisation.
- [EQTransformer](https://github.com/smousavi05/EQTransformer) - Neural network for simultaneous earthquake detection and phase picking.
- [EQcorrscan](https://github.com/eqcorrscan/eqcorrscan) - Template matching and cross-correlation for earthquake detection.
- [REDPy](https://code.usgs.gov/vsc/seis/tools/REDPy) - Detect and cluster repeating earthquakes.
- [SeisBench](https://github.com/seisbench/seisbench) - Seismic ML datasets and pretrained models, including experimental DAS support.

## Volcano monitoring

- [VOISS-Net](https://github.com/darren-tpk/voiss-net) - CNN-based classification of volcanic seismic and infrasound spectrograms.
- [VolPick](https://github.com/zhong-yy/volpick) - Phase picking for volcano-tectonic and long-period earthquakes.

## Software ecosystems

- [DASDAE](https://dasdae.org/) - Interoperable Python tools for DAS research.
