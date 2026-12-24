# Control Charts and Machine Learning for Anomaly Detection in Manufacturing

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

Chủ biên · Kim Phuc Tran  
Springer · 2022 · Springer Series in Reliability Engineering

[Sách tại Springer](https://link.springer.com/book/10.1007/978-3-030-83819-5) · [Mở thí nghiệm](https://kimphuctran.github.io/control-charts-machine-learning/?lang=vi) · [Mô hình Python](lab.py) · [Bài tập](EXERCISES.md) · [BibTeX](book.bib)

## Biểu đồ nào phát hiện dịch chuyển nhỏ sớm hơn?

Một đại lượng đo trong sản xuất dịch chuyển lên trên. Theo dõi biểu đồ Shewhart một phía và biểu đồ tổng tích lũy trên các chuỗi dữ liệu mô phỏng ghép cặp. Mỗi lần thử dừng chậm nhất ở quan sát thứ 2.000.

[![Thí nghiệm với các thông số ban đầu](preview.webp)](https://kimphuctran.github.io/control-charts-machine-learning/?lang=vi)

Khi quá trình dịch chuyển 0,75 độ lệch chuẩn, số quan sát trung bình ước tính trước khi có cảnh báo là 48,66 với Shewhart và 13,47 với CUSUM. Mỗi lần thử được giới hạn ở 2.000 quan sát.

Lấy trường hợp không dịch chuyển làm mốc. So sánh các giá trị trung bình khi quá trình còn trong kiểm soát với sai số chuẩn Monte Carlo tương ứng trước khi diễn giải sự thay đổi về độ trễ phát hiện.

## Tái lập ví dụ

[Tải bài thực hành](https://github.com/kimphuctran/control-charts-machine-learning/archive/refs/heads/master.zip), giải nén rồi mở cửa sổ dòng lệnh trong thư mục chứa `lab.py`. Dùng Python 3.10 trở lên. Mô hình chỉ sử dụng thư viện chuẩn.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Mở `index.html` để thực hành ngoại tuyến. Chọn **Ghim để so sánh**, di chuyển thanh trượt rồi so sánh các cột mới với vạch đen. Mục **Tái hiện cấu hình này bằng Python** cho biết lệnh tương ứng với thông số đã chọn. Tệp CSV giữ nguyên các kết quả chưa làm tròn.

Để tính lại mọi cấu hình và tạo lại `index.html`, chạy `python tools/build.py` tại thư mục gốc của kho mã. Chương trình đọc [thông tin sách](book.json) rồi chạy `lab.py` cho từng cấu hình.

## Thông tin sách

ISBN bản in 978-3-030-83818-8 · ISBN bản điện tử 978-3-030-83819-5 · [DOI 10.1007/978-3-030-83819-5](https://doi.org/10.1007/978-3-030-83819-5)

Tên tác giả hoặc chủ biên ở trên thuộc về cuốn sách. Bài thực hành độc lập này dùng dữ liệu mô phỏng, không trích nội dung hay kết quả nghiên cứu từ các chương sách.

[Tất cả bài thực hành](https://kimphuctran.github.io/book-labs/?lang=vi) · [Sách và kỷ yếu hội nghị](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
