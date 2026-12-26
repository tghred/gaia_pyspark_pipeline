# gaia_pipeline/validation.py
from astroquery.vizier import Vizier
import logging

logger = logging.getLogger(__name__)


def fetch_hunt_reffert(cluster="Melotte_22"):
    """Fetch Hunt & Reffert 2023 members for a cluster from VizieR."""
    Vizier.ROW_LIMIT = -1
    cats = Vizier.get_catalogs("J/A+A/673/A114")
    for tbl in cats:
        if "Source" in tbl.colnames or "source_id" in tbl.colnames:
            df = tbl.to_pandas()
            break
    name_col = next((c for c in df.columns if "Name" in c or "Cluster" in c), None)
    if name_col:
        df = df[df[name_col].astype(str).str.contains(cluster, case=False, na=False)]
    logger.info(f"Fetched {len(df)} members for {cluster}")
    return df


def precision_recall_f1(detected, reference):
    """Compute precision, recall, F1 between detected and reference members."""
    d = set(detected.astype(str).str.strip())
    r = set(reference.astype(str).str.strip())
    tp = len(d & r)
    fp = len(d - r)
    fn = len(r - d)
    p = tp / (tp + fp) if (tp + fp) else 0
    rec = tp / (tp + fn) if (tp + fn) else 0
    f1 = 2 * p * rec / (p + rec) if (p + rec) else 0
    return dict(tp=tp, fp=fp, fn=fn, precision=p, recall=rec, f1=f1)