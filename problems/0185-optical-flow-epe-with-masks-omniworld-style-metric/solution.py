from typing import Optional, Union

try:
    import numpy as np
except Exception:
    np = None

ArrayLike = Union[list, "np.ndarray"]

def flow_epe(pred: ArrayLike,
             gt: ArrayLike,
             mask: Optional[ArrayLike] = None,
             max_flow: Optional[float] = None) -> float:
    """
    Compute mean End-Point Error (EPE) between predicted and ground-truth optical flow.
    Args:
        pred, gt: (H, W, 2) lists or NumPy arrays.
        mask: optional (H, W) or broadcastable to (H, W); 1=include, 0=ignore.
        max_flow: optional float; clip per-pixel EPE to this value.
    Returns:
        float: mean EPE over valid pixels. Returns -1 on invalid input or if no valid pixels.
    """
    # Your implementation here
    if np is None:
        return -1.0

    try:
        pred = np.asarray(pred, dtype = np.float64)
        gt = np.asarray(gt, dtype = np.float64)
    except Exception:
        return -1

    if pred.shape != gt.shape or pred.ndim != 3 or pred.shape[-1]!=2:
        return -1.0
    
    diff = pred - gt

    euc_dis = np.sqrt(np.sum(diff**2, axis = -1))

    valid = np.isfinite(euc_dis)

    

    if mask is not None:
        try:
            mask = np.asarray(mask, dtype = np.float64)
        except Exception:
            return -1

        try:
            mask = np.broadcast_to(mask, euc_dis.shape)
        except Exception:
            return -1
        valid &= (mask>0)
    epe = euc_dis[valid]

    if max_flow is not None:
        if not np.isfinite(max_flow):
            return -1

        epe = np.minimum(epe, max_flow)

    if epe.size ==0:
        return -1.0


    return float(np.mean(epe))





