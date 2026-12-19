import os
import numpy as np
import pandas as pd
from nilearn.datasets import fetch_atlas_difumo
from nilearn.maskers import NiftiMapsMasker

parcellations = [128, 256, 512]#, 1024]

subject_df = pd.read_csv("processed_data/valid_subjects.csv")
subject_df = subject_df[subject_df["valid_ts64"] == True]

for n in parcellations:
    try:
        os.makedirs(f"processed_data/fmri{n}", exist_ok=False)
    except FileExistsError:
        pass
    print(f"Processing parcellation with {n} regions...")
    atlas = fetch_atlas_difumo(dimension=n, resolution_mm=2)
    masker = NiftiMapsMasker(maps_img=atlas.maps, standardize=True, memory="nilearn_cache", verbose=5)

    for subject_id in subject_df["subject_id"]:
        ts_file = f"processed_data/fmri{n}/{subject_id}_ts{n}.npy"
        if not os.path.exists(ts_file):
            fmri_file = subject_df.loc[subject_df["subject_id"] == subject_id]["fmri_file_path"].values[0]
            time_series = masker.fit_transform(fmri_file)
            np.save(ts_file, time_series)