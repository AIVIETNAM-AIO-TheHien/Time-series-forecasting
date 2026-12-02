# Gridbreaker Datathon 2026 · Dự báo Revenue và COGS

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](requirements.txt)
[![LightGBM](https://img.shields.io/badge/LightGBM-238636)](src/train_model.py)
[![Optuna](https://img.shields.io/badge/Optuna-B45309)](scripts/run_tuning.py)
[![Datathon 2026 Top 50](https://img.shields.io/badge/Datathon%202026-Top%2050-8250DF)](#certificate)

Task 3 dự báo doanh thu (`Revenue`) và giá vốn (`COGS`) theo ngày từ dữ liệu bán hàng của cuộc thi.

## Certificate

![Chứng nhận Top 50 Gridbreaker Datathon 2026 của đội Eternal Scholar](CER.png)

*Chứng nhận Top 50 Gridbreaker Datathon 2026 của đội Eternal Scholar.*

## Kết quả dự báo

[Xem submission](submissions/submission.csv) · [Xem kết quả validation](reports/task3/validation_metrics.csv) · [Chạy nhanh](#chạy-nhanh)

![Dự báo doanh thu và giá vốn tổng hợp theo tháng](reports/task3/fig_15_submission_monthly_forecast.png)

*Biểu đồ tổng hợp theo tháng từ 548 dòng dự báo theo ngày, từ 2023-01-01 đến hết 2024-07-01. Điểm tháng 7/2024 chỉ gồm ngày 01/07.*

## Chạy nhanh

```bash
git clone https://github.com/AIVIETNAM-AIO-TheHien/Time-series-forecasting.git
cd Time-series-forecasting
```

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS và Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Tạo thư mục `data/raw/` và đặt `sales.csv` từ bộ dữ liệu cuộc thi vào đó. File cần ba cột `Date`, `Revenue` và `COGS`. Cột `Date` dùng định dạng ngày như `2022-12-31`.

Chạy từ thư mục gốc của repo sau khi kích hoạt môi trường ảo.

```bash
python -m pip install -r requirements.txt
python -m scripts.run_pipeline
```

Pipeline dùng [bộ tham số LightGBM có sẵn](configs/best_lgb_params.json) và ghi dự báo vào `outputs/submission.csv`. Nếu thiếu file JSON, pipeline dùng tham số mặc định của mô hình.

## Tuning và tạo hình

Dùng bộ tham số có sẵn để tạo hình sau khi chạy dự báo.

```bash
python -m scripts.make_task3_figures
```

Nếu muốn thử lại bước tuning, chạy 30 lượt Optuna và dùng cùng bộ tham số vừa tìm được cho cả dự báo lẫn tạo hình.

```bash
python -m scripts.run_tuning
python -m scripts.run_pipeline --best-params outputs/best_lgb_params.json
python -m scripts.make_task3_figures --best-params outputs/best_lgb_params.json
```

Kết quả tạo hình nằm trong `outputs/task3/`. Chế độ chạy nhanh và cơ chế xử lý lỗi có thể tạo hình thông báo tại vị trí của các biểu đồ mô hình. [Hướng dẫn tạo và kiểm tra hình](reports/task3/README.md)

## Mô hình và validation

Pipeline tạo đặc trưng từ lịch, gồm chu kỳ theo tuần và theo mùa, ngày lễ, Tết và các đợt khuyến mãi. Với mỗi chỉ tiêu, pipeline phối hợp LightGBM cơ sở với các mô hình chuyên biệt theo quý, sau đó blend với Ridge và hiệu chỉnh dự báo.

Bảng validation ghi chỉ số của hai chỉ tiêu trên Fold A, B và C. Optuna dùng Revenue trên Fold A để chọn tham số cho LightGBM. Khi đọc điểm Fold A, cần tính đến việc fold này đã tham gia tuning. [Bảng chỉ số theo fold](reports/task3/validation_metrics.csv)

## Cấu trúc repo

| Vị trí | Nội dung |
| --- | --- |
| [`scripts/`](scripts/) | Lệnh dự báo, tuning, tạo hình và làm sạch dữ liệu BI |
| [`src/`](src/) | Đặc trưng, huấn luyện và validation. Pipeline dùng `tune_hyperparams.py` để tuning. |
| [`configs/`](configs/) | Tham số LightGBM có sẵn |
| [`reports/`](reports/) | Kết quả Task 3 đã lưu và hai báo cáo BI |
| [`submissions/`](submissions/) | Bản dự báo để tải và đối chiếu |
| [`notebooks/`](notebooks/) | Phân tích SHAP cho Revenue |
| `data/` và `outputs/` | Dữ liệu đầu vào và kết quả chạy cục bộ, được Git bỏ qua |

## Báo cáo BI và phân tích SHAP

- **BI.** Đặt bộ CSV đầy đủ của cuộc thi vào `data/raw/`, rồi chạy `python -m scripts.clean_data` từ thư mục gốc. Các bảng đã xử lý được ghi vào `data/processed/bi/`. [Product Analysis](reports/bi/Product%20Analysis.pdf) · [Revenue and Profitability](reports/bi/Revenue%20and%20Profitability.pdf)
- **SHAP.** Chạy notebook với thư mục làm việc là `notebooks/`. Chuẩn bị riêng `X_train.csv`, `y_revenue_train.csv` và `X_val.csv` trong `data/processed/`. Notebook huấn luyện một LightGBM riêng cho Revenue và lưu `shap_summary_revenue.png` trong `outputs/shap/`. [Notebook SHAP](notebooks/shap_analysis.ipynb)
