import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# Input
EXCEL_PATH = r"C:\Users\YourName\Desktop\CUR.xlsx"
#Output
OUT_PNG = "heatmap.png"  

def read_first_sheet(path: str):
    xls = pd.ExcelFile(path)
    sheet = xls.sheet_names[0]
    df = pd.read_excel(path, sheet_name=sheet)
    return sheet, df

def infer_row_label_col(df: pd.DataFrame) -> str:
    for k in ["ACID","PAH","Name","ID","Compound","Sample"]:
        if k in df.columns:
            return k
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]):
            return c
    return df.columns[0]

def pick_times_like_font() -> str:
    available = {f.name for f in fm.fontManager.ttflist}
    if "Times New Roman" in available:
        return "Times New Roman"
    if "Nimbus Roman" in available:
        return "Nimbus Roman"
    if "Liberation Serif" in available:
        return "Liberation Serif"
    return "DejaVu Serif"

def main():
    chosen_font = pick_times_like_font()
    plt.rcParams["font.family"] = chosen_font
    plt.rcParams["axes.unicode_minus"] = False

    sheet, df = read_first_sheet(EXCEL_PATH)
    row_label_col = infer_row_label_col(df)

    value_cols = [c for c in df.columns if c != row_label_col]
    mat = df[value_cols].apply(pd.to_numeric, errors="coerce").to_numpy()

    row_labels = df[row_label_col].astype(str).tolist()
    col_labels = [str(c) for c in value_cols]

    fig, ax = plt.subplots(figsize=(9, 11))
    im = ax.imshow(mat, aspect="auto")

    ax.set_xticks(np.arange(len(col_labels)))
    ax.set_xticklabels(col_labels, fontsize=20, fontweight="bold")
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels, fontsize=13, fontweight="bold")

    ax.set_title(f"Heatmap - {sheet}", fontsize=24, fontweight="bold")

    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Value", fontsize=20, fontweight="bold")
    cbar.ax.tick_params(labelsize=20)
    for t in cbar.ax.get_yticklabels():
        t.set_fontweight("bold")

    fig.subplots_adjust(left=0.38, right=0.95, top=0.92, bottom=0.06)
    fig.savefig(OUT_PNG, dpi=300)
    plt.close(fig)

    print("Saved:", OUT_PNG)
    print("Font used:", chosen_font)

if __name__ == "__main__":
    main()