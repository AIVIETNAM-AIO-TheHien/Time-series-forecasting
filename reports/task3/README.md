# Hình và kết quả validation Task 3

Thư mục này lưu hình và bảng đã công bố cùng [bản dự báo](../../submissions/submission.csv). Khi tạo lại hình bằng lệnh mặc định, script ghi kết quả vào `outputs/task3/`.

## Tạo lại hình

Chạy từ thư mục gốc sau khi [tạo dự báo](../../README.md#chạy-nhanh). Script đọc `data/raw/sales.csv`, `outputs/submission.csv` và bộ tham số `configs/best_lgb_params.json`.

```bash
python -m scripts.make_task3_figures
```

Nếu dự báo dùng tham số vừa tune, truyền cùng file JSON khi tạo hình.

```bash
python -m scripts.make_task3_figures --best-params outputs/best_lgb_params.json
```

Dùng `--out-dir` để chọn thư mục đích. Khi dùng `--clean`, script dọn theo danh sách tên file đầu ra mà nó tạo.

```bash
python -m scripts.make_task3_figures --out-dir outputs/task3-preview --clean --skip-model-figures
```

`--skip-model-figures` tạo hình thông báo ở các vị trí cần huấn luyện lại. Script cũng có thể tạo hình thông báo khi một bước huấn luyện hoặc validation gặp lỗi. Để xác nhận một lần chạy đầy đủ, kiểm tra log và các CSV validation mới trong thư mục đầu ra. Tổng số PNG có thể vẫn là 16 khi một số hình là thông báo.

## Đọc kết quả

| Tệp | Nội dung |
| --- | --- |
| [Chú thích hình](figure_captions.md) và [manifest](figure_manifest.csv) | Danh mục 16 hình và nội dung từng hình |
| [Validation theo fold](validation_metrics.csv) | Chỉ số của Revenue và COGS trên Fold A, B và C |
| [Dự báo Revenue](validation_predictions_revenue.csv) và [dự báo COGS](validation_predictions_cogs.csv) | Giá trị thực tế và dự báo theo ngày trên Fold A, dùng cho các biểu đồ validation |
| [Feature importance](feature_importance.csv) | Mức độ quan trọng của đặc trưng trong LightGBM cơ sở |
| [Dự báo theo tháng](fig_15_submission_monthly_forecast.png) | Dự báo theo ngày từ submission được tổng hợp theo tháng |

[Quay lại tổng quan dự án](../../README.md)
