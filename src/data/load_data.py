import pandas as pd
import os


def load_data(datapath :str) -> pd.DataFrame:

    if not os.path.exists(datapath):
        raise FileNotFoundError("the data path does not exist")
    
    return pd.read_csv(datapath)