# Evaluating Modality for Behavioral Prediction in Neuroimaging Data

## Data - LEMON Dataset
- Source: [LEMON](https://fcon_1000.projects.nitrc.org/indi/retro/MPI_LEMON.html)
- Utilized Cyberduck to download the data as suggested by the dataset owners.
- Stored on external harddrive.

## Papers Referenced
- [papers directory](./papers/)

## Directories Excluded
- data directory - far too large and on external.
- processed_data directory - also large (~550MB). All .npy and .joblib
cache files (and 1 valid_subjects.csv file that was no longer used later in the project).
- nilearn_cache - where DiFuMo is located.
- .vscode - obvious.

## Project Flow

### EDA and Data Filtering
- [initial_sample_eda.ipynb](initial_sample_eda.ipynb) - Quick check of the shape of data and visualize.
- [load_dataset.ipynb](load_dataset.ipynb), [subject_selection.ipynb](subject_selection.ipynb), and [link_data.ipynb](link_data.ipynb) - Filter out subjects with missing/corrupted components: fMRI scans, EEG recordings, NEO-FFI questionnaire.
- [initial_fmri_baselines.ipynb](initial_fmri_baselines.ipynb) - Started as an attempt to produce fMRI baselines but became a notebook for filtering subjects with DiFuMo incompatible fMRI scans. Additionally, transformations from applying the DiFuMo brain atlas mask for 64-regions is in here, saved into processed_data directory.

### Transformations
- [nilearn_features.ipynb](nilearn_features.ipynb) - Look into the shape of traditional features.
- [process_fmri_dadi2020.py](process_fmri_dadi2020.py) - Script to preprocess DiFuMo for larger number of regions (preprocessed data not used yet). Also saved into processed_data directory.
- [precompute.ipynb](precompute.ipynb) - After several botched runs on EEG and fMRI baselines with weird results, fixing folds and label permutations ahead of time and saving as a joblib cache file in processed_data directory.
- [learned_features.ipynb](learned_features.ipynb) - Started as a notebook to look into the SwiFT feature embeddings and shape but ended up being a preprocessing notebook that saved embeddings to processed_data directory.

## Experiments
- [actual_initial_fmri_baseline](actual_initial_fmri_baseline.ipynb) - Run for the midterm presentation. General pipeline comes from here. Done before the precomputation transformations.
- [full_baselines.ipynb](full_baselines.ipynb) - Results for final presentation here and results are saved to [results directory](./results/). Also used in report.
- [initial_learned_feat_run.ipynb](initial_learned_feat_run.ipynb) - Run for results for final presentation here and results also saved to [results directory](./results/). Also used in report. 

## Visualizations
- [viz_analysis.ipynb](viz_analysis.ipynb) - Notebook where final presentation visuals come from. They weren't so good so I started a new notebook for report viz.
- [additional_viz.ipynb](additional_viz.ipynb) - Notebook where visualizations for final report are located.

## External
- [Swift directory](./SwiFT/) - Clone from GitHub.