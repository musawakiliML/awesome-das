# Software and Libraries

A curated list of software, frameworks, libraries used in DAS data processing, training, visualization, etc.

---

## General-Purpose DAS Libraries

- [DASCore](https://github.com/DASDAE/dascore) - Python library for reading, processing and visualising DAS data across multiple file formats.

- [Xdas](https://github.com/xdas-dev/xdas) - Python framework for managing and processing large DAS datasets using labelled multidimensional arrays and larger-than-memory computations.

- [DASPy](https://github.com/HMZ-03/DASPy) - Python toolbox for DAS seismology, providing signal processing, denoising, wavefield decomposition and strain-to-velocity conversion.

## Complementary Seismological Tools

- [ObsPy](https://github.com/obspy/obspy) - Python framework for seismic waveform processing, instrument-response correction and access to seismological data services.

- [PhaseNet](https://github.com/AI4EPS/PhaseNet) - Deep neural network for automatic P- and S-wave arrival-time picking on conventional seismic waveforms.

- [PyOcto](https://github.com/yetinam/pyocto) - High-throughput seismic phase association software for constructing earthquake catalogues from phase picks.

- [GaMMA](https://github.com/AI4EPS/GaMMA) - Earthquake phase association method based on Bayesian Gaussian mixture modelling.

### Seismic Data Analysis

- [PySeis](https://github.com/n1az/pyseis) - Python package for environmental seismology, providing seismic data preparation, processing, analysis and visualisation tools.

### Earthquake Detection & Association

- [EQTransformer](https://github.com/smousavi05/EQTransformer) - Attention-based deep learning model for simultaneous earthquake detection, P- and S-wave picking and uncertainty estimation.

- [EQcorrscan](https://github.com/eqcorrscan/eqcorrscan) - Python toolkit for earthquake detection and analysis using template matching, subspace detection and waveform cross-correlation.

- [REDPy](https://code.usgs.gov/vsc/seis/tools/REDPy) - Automated detection and clustering of repeating earthquakes from continuous seismic recordings using waveform similarity.

### Machine Learning Frameworks

- [SeisBench](https://github.com/seisbench/seisbench) - Python framework providing unified access to seismic benchmark datasets, pretrained models and machine learning workflows, including experimental DAS support.

## Data Management & Conversion

- [h5py](https://www.h5py.org/) - Python interface for reading, writing and manipulating HDF5 files, a widely used storage format for DAS recordings.

- [segyio](https://github.com/equinor/segyio) - High-performance library with Python bindings for reading and writing SEG-Y and Seismic Unix data.

- [das-convert](https://git.pyrocko.org/pyrocko/das-convert) - High-throughput conversion and downsampling of DAS recordings into conventional seismological formats, including MiniSEED.

- [dastools](https://git.gfz-potsdam.de/geofon/dastools) - Utilities for reading, manipulating, converting and serving DAS waveform data.

## Signal Processing

- [distpy](https://github.com/Schlumberger/distpy) - Open-source Python framework for developing parallel and scalable DAS data processing workflows.

- [lightguide](https://github.com/pyrocko/lightguide) - Python package for DAS data handling, signal filtering, denoising and numerical modelling, integrated with Pyrocko.

## Machine Learning & Deep Learning

- [PhaseNet-DAS](https://ai4eps.github.io/EQNet/phasenet_das/) - Deep learning model trained through semi-supervised learning for picking P- and S-wave arrivals from DAS recordings.

- [DAS-SPP](https://github.com/mirianacorsaro/DAS-SPP) - Transformer-U-Net model for seismic phase picking on DAS data, combining local spatial features with long-range dependencies.

- [DenoiseDAS](https://github.com/Denolle-Lab/Shi_etal_2023_denoiseDAS) - Deep learning-based research workflow combining DAS denoising, seismic phase picking and earthquake association.

- [EQNet](https://github.com/AI4EPS/EQNet) - Deep learning framework for seismic phase picking, including PhaseNet, PhaseNet+, PhaseNet-TF and PhaseNet-DAS.

- [DeepSubDAS](https://seisbench.readthedocs.io/en/stable/pages/documentation/models/das_models.html#deepsubdas) - DeepLabV3-based earthquake phase picker developed for submarine DAS recordings, with an implementation available in SeisBench.

- [MLDAS](https://github.com/DAS-RCN/mldas) - Python package for analysing DAS data and training machine learning models.

- [jDAS](https://github.com/martijnende/jDAS) - Self-supervised deep learning model that exploits spatial signal coherence to denoise DAS recordings.

## Visualisation

- [Snuffler (Pyrocko)](https://pyrocko.org/docs/current/apps/snuffler/tutorial.html) - Interactive seismic waveform browser supporting multichannel data exploration and waterfall visualisation.

## Volcano Monitoring

- [VOISS-Net](https://github.com/darren-tpk/voiss-net) - Convolutional neural networks for near-real-time detection and classification of volcanic seismic and infrasound signals using spectrograms.

- [VolPick](https://github.com/zhong-yy/volpick) - Deep learning phase-picking models designed for volcano-tectonic and long-period earthquakes, with pretrained weights available through SeisBench.

## Numerical Modelling

- [Pyrocko-GF](https://pyrocko.org/docs/current/topics/pyrocko-gf.html) - Green's function-based geophysical forward modelling framework supporting synthetic DAS strain and strain-rate calculations through Lightguide.

## Software Ecosystems

- [DASDAE](https://dasdae.org/) - Distributed Acoustic Sensing Data Analysis Ecosystem providing interoperable Python libraries for DAS processing, data access and visualisation.
