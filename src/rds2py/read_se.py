"""Functions for parsing Bioconductor `SummarizedExperiment` objects.

This module provides parsers for converting Bioconductor's `SummarizedExperiment`
objects into their Python equivalents.
"""

from .generics import _dispatcher
from .rdsutils import get_class
from .read_matrix import MatrixWrapper

__author__ = "jkanche"
__copyright__ = "jkanche"
__license__ = "MIT"


def _sanitize_empty_frame(frame, nrows):
    if frame.shape == (0, 0):
        from biocframe import BiocFrame

        return BiocFrame(number_of_rows=nrows)

    return frame


def _sanitize_assays(assays):
    res = {}
    for k, v in assays.items():
        if isinstance(v, MatrixWrapper):
            res[k] = v.matrix
        else:
            res[k] = v

    return res


def read_summarized_experiment(robject: dict, **kwargs):
    """Convert an R SummarizedExperiment to Python
    :py:class:`~summarizedexperiment.SummarizedExperiment.SummarizedExperiment`.

    Args:
        robject:
            Dictionary containing parsed SummarizedExperiment data.

        **kwargs:
            Additional arguments.

    Returns:
        A `SummarizedExperiment` from the R object.
    """

    _cls = get_class(robject)

    if _cls not in ["SummarizedExperiment"]:
        raise RuntimeError(f"`robject` does not contain a 'SummarizedExperiment' object, contains `{_cls}`.")

    # parse assays  names
    robj_asys = {}
    assay_dims = (0, 0)
    assays_node = robject["attributes"].get("assays", None)
    if assays_node is not None and assays_node.get("type", None) != "null":
        asy_names = list(
            _dispatcher(
                assays_node["attributes"]["data"]["attributes"]["listData"]["attributes"]["names"],
                **kwargs,
            )
        )
        for idx, asyname in enumerate(asy_names):
            idx_asy = assays_node["attributes"]["data"]["attributes"]["listData"]["data"][idx]

            robj_asys[asyname] = _dispatcher(idx_asy, **kwargs)
            if assay_dims == (0, 0) and hasattr(robj_asys[asyname], "shape"):
                assay_dims = robj_asys[asyname].shape

    # parse coldata
    robj_coldata = _sanitize_empty_frame(_dispatcher(robject["attributes"]["colData"], **kwargs), assay_dims[1])

    # parse rowdata
    robj_rowdata = _sanitize_empty_frame(_dispatcher(robject["attributes"]["elementMetadata"], **kwargs), assay_dims[0])

    # parse rownames
    robj_rownames = None
    names_node = robject["attributes"].get("NAMES", None)
    if names_node is not None and names_node.get("type", None) != "null":
        _tmp_rownames = _dispatcher(names_node, **kwargs)
        if _tmp_rownames is not None:
            robj_rownames = list(_tmp_rownames)

    from summarizedexperiment import SummarizedExperiment

    return SummarizedExperiment(
        assays=_sanitize_assays(robj_asys),
        row_data=robj_rowdata,
        column_data=robj_coldata,
        row_names=robj_rownames,
    )


def read_ranged_summarized_experiment(robject: dict, **kwargs):
    """Convert an R RangedSummarizedExperiment to its Python equivalent.

    Args:
        robject:
            Dictionary containing parsed SummarizedExperiment data.

        **kwargs:
            Additional arguments.

    Returns:
        A Python RangedSummarizedExperiment object.
    """

    _cls = get_class(robject)

    if _cls not in ["RangedSummarizedExperiment"]:
        raise RuntimeError(f"`robject` does not contain a 'RangedSummarizedExperiment' object, contains `{_cls}`.")

    robject["class_name"] = "SummarizedExperiment"
    _se = _dispatcher(robject, **kwargs)

    # parse rowRanges
    row_ranges_data = None
    if "rowRanges" in robject["attributes"]:
        row_ranges_data = _dispatcher(robject["attributes"]["rowRanges"], **kwargs)

    # In R, RangedSummarizedExperiment stores rowData in mcols(rowRanges) and rownames in names(rowRanges)
    row_data = _se.row_data
    row_names = _se.row_names
    if row_ranges_data is not None:
        if row_data.shape[1] == 0:
            _rr_mcols = getattr(row_ranges_data, "mcols", None)
            if _rr_mcols is None:
                _rr_mcols = getattr(row_ranges_data, "element_metadata", None)
            if _rr_mcols is not None and _rr_mcols.shape[1] > 0:
                row_data = _rr_mcols

        if row_names is None:
            _rr_names = getattr(row_ranges_data, "names", None)
            if _rr_names is not None:
                row_names = list(_rr_names)

    from summarizedexperiment import RangedSummarizedExperiment

    return RangedSummarizedExperiment(
        assays=_se.assays,
        row_data=row_data,
        column_data=_se.column_data,
        row_ranges=row_ranges_data,
        row_names=row_names,
        column_names=_se.column_names,
    )
