# eSEN 模型權重（esen-sm-conserving-all-omol）

eSEN 是 Meta FAIR Chemistry 用 OMol25 資料集訓練的模型，可以快速計算分子的能量和受力。[tsfinder](https://github.com/chihyu-wang-tsmc/tsfinder) 的行程二（`search`）用它篩選過渡態候選。

檔案和官方版本完全相同，沒有修改。

| 檔案 | 用途 |
|---|---|
| `checkpoints/esen_sm_conserving_all.pt` | 模型權重，50,958,067 bytes |
| `references/iso_atom_elem_refs.yaml` | 原子參考能量，fairchem 載入模型時需要 |
| `install.py` | 核對校驗碼，並放進 fairchem 的快取 |
| `LICENSE`、`USE_POLICY.md` | 授權條款與使用規範 |

## 安裝

在 Linux 或 WSL 執行，需要 Python 3.8 以上，不用安裝其他套件：

```bash
git clone --depth 1 https://github.com/chihyu-wang-tsmc/eSEN-checkpoint
cd eSEN-checkpoint
python3 install.py
```

模型會放到 `~/.cache/fairchem`，已有的檔案不會被覆蓋。

## 在 tsfinder 使用

`HF_HUB_OFFLINE=1` 會讓程式只用本機檔案，不連線到 HuggingFace：

```bash
export HF_HUB_OFFLINE=1
uv run --no-sync --with fairchem-core==2.21.0 python -m tsfind.cli doctor
```

`fairchem-core` 請用 2.21.0。

## 來源與授權

| 項目 | 內容 |
|---|---|
| 來源 | HuggingFace [facebook/OMol25](https://huggingface.co/facebook/OMol25)，版本 `86135c8d92d190418a2f2748aa0592f653b5a9e3` |
| SHA-256（權重） | `01f63da2d071e39fc46a5f22f8369d0fc9de317ab2ef361a76603f5661238025` |
| 授權 | FAIR Chemistry License v1，全文在 `LICENSE` |

- 使用這些檔案就要遵守 `LICENSE` 和 `USE_POLICY.md`。
- 再提供給別人時，要沿用同樣的條款，並附上 `LICENSE`。
- 發表研究結果時，要註明使用了這個模型。

其他檔案的 SHA-256 在 `SHA256SUMS`。
