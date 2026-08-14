import pandas as pd
import math
import matplotlib.pyplot as plt
import seaborn as sns
from config.paths import FIGURES_DIR
from config.defaults import CHURN_COLORS
from typing import Literal
from matplotlib.axes import Axes
from pathlib import Path
from pandas.api.types import is_object_dtype

def format_feature_name(name: str) -> str:
    return name.replace("_", " ").title()

def compute_feature_distribution(df: pd.DataFrame, 
                                 feature: str, 
                                 target: str | None = None, 
                                 metric: Literal["count", "percent"]="count"
                                 ) -> pd.DataFrame:
    """
    Compute the distribution of a feature.

    If a target is provided, returns the distribution of the feature
    across target classes. Otherwise returns the overall feature
    distribution.
    """
    if target is None:
        if metric == "percent":
            return (df[feature].value_counts(normalize=True)*100).reset_index(name="percent")
        else:
            return df[feature].value_counts().reset_index(name="count")
    df_summary = pd.crosstab(df[feature], df[target])
    if metric=='count':
        return df_summary.reset_index().melt(id_vars=feature, var_name=target, value_name="count")
    df_summary["total"] = df_summary.sum(axis=1)
    percent_df = df_summary.div(df_summary["total"], axis=0) * 100

    percent_df = percent_df.drop(columns=["total"])
    percent_df = percent_df.reset_index()
    percent_df = percent_df.melt(id_vars=feature, var_name=target, value_name="percent")
    return percent_df

def style_axes(ax: Axes):
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

def calculate_subplot_layout(length):
    ncols = 4 if length==4 else min(length, 3)
    return ncols, math.ceil(length / ncols)

def save_figure(fig, save_path):
    fig.savefig(
        save_path,
        dpi=300,
        bbox_inches="tight",
    )
    return f"Figure saved at: {save_path}"

def plot_features_distributions(data: pd.DataFrame, 
                                       features: list[str],
                                       target: str,
                                       figure_size: tuple[int, int] = (14, 10), 
                                       group_name: str|None = None, 
                                       orientation: Literal["horizontal", "vertical"] = "vertical",
                                       title_size: int = 12, 
                                       metric: Literal["percent", "count"] = "percent",  
                                       palette = None,
                                       output_dir: Path|None = None):
    """
    Plot the distribution of a list of mixed features grouped by the target variable.
    """
    ncols, nrows = calculate_subplot_layout(len(features))

    fig, axes = plt.subplots(nrows, ncols, figsize=figure_size)
    axes = axes.flatten()
    group_name = format_feature_name(group_name) if group_name is not None else None
    fig.suptitle(
        f"Distributions of {group_name or None} features",
        fontsize=title_size,
        fontweight="bold"
    )
    for i, col in enumerate(features):
        ax = axes[i]
        if is_object_dtype(data[col]) or isinstance(data[col].dtype, pd.CategoricalDtype):
            plot_categorical_feature_distribution(data, col, target, ax, metric, orientation=orientation, palette=palette)
        else:
            plot_numerical_feature_distribution(data, col, target, ax, palette=palette)

    for j in range(i + 1, len(axes)):
        fig.delaxes(axes[j])

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    if output_dir:
        save_figure(fig, output_dir / f"{group_name.lower().replace(" ","_")}_features_distribution.png")
    return fig, axes

def plot_numerical_feature_distribution(data: pd.DataFrame,
                                        feature: str,
                                        target: str | None = None,
                                        ax: Axes | None = None,
                                        figure_size: tuple[int, int] = (4,4),
                                        output_dir: Path | None = None, 
                                        palette = None):
    """
    Plot the distribution of single numerical features grouped or not by a target variable.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figure_size)
    else:
        fig = ax.figure
    feature_name = format_feature_name(feature)
    ax.set_title(f"{feature_name} Feature Distribution")
    style_axes(ax)
    sns.histplot(data, x=feature, hue=target, kde=True, ax=ax, palette=palette)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    if output_dir is not None:
        save_figure(fig, output_dir / f"{feature.lower()}_feature_distribution.png")
    return fig, ax

def plot_categorical_feature_distribution(data: pd.DataFrame,
                             feature: str,
                             target :str | None = None, 
                             ax: Axes | None = None, 
                             metric: Literal["percent", "count"]="percent", 
                             figure_size: tuple[int, int] = (3, 3), 
                             orientation: Literal["horizontal", "vertical"] = "vertical", 
                             palette = None,
                             output_dir: Path | None = None):
    """
    Plot the distribution of single categorical features grouped or not by a target variable.
    """
    df_plot = compute_feature_distribution(data, feature, target, metric)
    if ax is None:
        fig, ax = plt.subplots(figsize=figure_size)
    else:
        fig = ax.figure
    feature_name = format_feature_name(feature)
    ax.set_title(f"{feature} Feature Distribution")
    if orientation == "horizontal":
        sns.barplot(data=df_plot, y=feature, x=metric, hue=target, ax=ax, palette=palette)
        ax.set_xlabel(metric)
        ax.set_ylabel("")
    else:
        sns.barplot(data=df_plot, x=feature, y=metric, hue=target, ax=ax, palette=palette)
        ax.set_ylabel(metric)
        ax.set_xlabel("")
    style_axes(ax)
    fmt = "%.1f%%" if metric == "percent" else "%d"
    for container in ax.containers:
        ax.bar_label(container, fmt=fmt)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    if output_dir is not None:
        save_figure(fig, output_dir / f"{feature.lower()}_feature_distribution.png")
    return fig, ax