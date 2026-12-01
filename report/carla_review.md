# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Dãy nhà đỏ bên trái và hai vạch vàng dẫn thẳng tới sườn buýt. Người đã bước ra giữa khoảng hai bánh.
- Nhận xét nhãn: Mask buýt còn 98.6% diện tích so với khi không bị che. Box người #3 rộng 42 × 128 px. Giữ box #3 vì cạnh dưới tới bàn chân trên mặt đường và hai cạnh bên bao hết dáng bước giữa hai bánh buýt.
- Cần cải thiện kịch bản: Lấy thêm thời điểm ngay trước khi người vượt mép đầu xe.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Tán cây lấn vào nóc buýt ở phía trái. Người đang bước sát đầu xe, giữa lề cao và tường đá.
- Nhận xét nhãn: Mask buýt còn 93.8% diện tích so với khi không bị che. Box người #3 rộng 48 × 145 px. Ở góc trên trái của buýt, mask vàng ngắt theo cụm lá che nóc. Giữ đường biên này để tán lá nằm ngoài mask xe.
- Cần cải thiện kịch bản: Dời điểm dừng buýt về sát lề để phân biệt người đi trên hè với người xuống lòng đường.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Người nằm ngay trên vạch đôi, phía sau là khoảng đường rộng với các cột đèn. Cảnh khá sáng dù trời tối.
- Nhận xét nhãn: Mask buýt còn 98.7% diện tích so với khi không bị che. Box người #3 rộng 40 × 120 px. Chân người #3 xuống thấp hơn gầm buýt, ngay cạnh vạch đôi. Cạnh dưới của box theo tới bàn chân nên giữ nguyên.
- Cần cải thiện kịch bản: Giảm độ sáng đèn đường và giữ một lượt ánh sáng hiện tại để so sánh khả năng thấy người.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Thân cây tiền cảnh che một phần đuôi buýt. Một ô tô ở khoảng trống bên phải giúp cảnh có thêm chiều sâu.
- Nhận xét nhãn: Mask buýt còn 92.6% diện tích so với khi không bị che. Box người #3 rộng 44 × 123 px. Xe con #16 còn 129 × 39 px (100.0%); giữ box theo phần thấy được.
- Cần cải thiện kịch bản: Cho ô tô bên phải tiến gần giao cắt hơn và ghi hình trước khi người bước qua.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Buýt phủ gần hết chiều ngang đoạn đường cạnh chậu hoa. Người ở gần tim đường, một mảnh xe khác lọt dưới gầm.
- Nhận xét nhãn: Mask buýt còn 98.7% diện tích so với khi không bị che. Box người #3 rộng 46 × 156 px. Xe con #4 còn 77 × 5 px (1.2%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ.
- Cần cải thiện kịch bản: Dịch xe con sang bên đến khi nhìn được cả cụm đèn và một bánh.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Buýt chắn ba vạch làn trước dãy nhà mái đỏ. Người ở nửa phải của thân xe và đã lộ cả người.
- Nhận xét nhãn: Mask buýt còn 98.5% diện tích so với khi không bị che. Box người #3 rộng 44 × 138 px. Ở nửa phải thân buýt, mask người tách được phần chân nhô xuống dưới gầm. Box #3 bao đủ cả đoạn này.
- Cần cải thiện kịch bản: Thay đổi góc đỗ buýt giữa ngang và chéo để có thêm các mức che.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Ô tô tối màu cắt mép trái ảnh, còn người đi ngay trước sườn buýt. Nền nhà đỏ và khoảng vỉa hè làm rõ giao lộ.
- Nhận xét nhãn: Mask buýt còn 98.6% diện tích so với khi không bị che. Box người #3 rộng 38 × 119 px. Xe con #7 còn 82 × 18 px (18.3%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ. Xe con #12 còn 207 × 71 px (93.5%); giữ box theo phần thấy được.
- Cần cải thiện kịch bản: Giữ xe mép trái chạy qua và lấy thêm thời điểm nó vào trọn khung.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Đèn trong hầm làm tường bên phải sáng mạnh. Người hiện rõ cạnh bánh sau còn mặt đường phản sáng.
- Nhận xét nhãn: Mask buýt còn 98.6% diện tích so với khi không bị che. Box người #3 rộng 49 × 138 px. Xe con #2 còn 38 × 9 px (3.1%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ.
- Cần cải thiện kịch bản: Lấy cặp ảnh tại cửa hầm và ngoài hầm cùng một vị trí tương đối của người.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Buýt nổi rõ trên nền nhà trắng. Người đứng lệch phải, giữa hai bánh, trên nền đường khá sáng.
- Nhận xét nhãn: Mask buýt còn 98.8% diện tích so với khi không bị che. Box người #3 rộng 43 × 133 px. Vạch làn sáng chạy tới sát bàn chân #3. Mask đỏ dừng ở chân, còn vạch đường nằm ngoài mask nên giữ nhãn người.
- Cần cải thiện kịch bản: Cho người khởi hành từ phía tòa nhà và bước ra ở đầu xe.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong ở góc trái dẫn ra sườn buýt. Người chồng hình lên bánh sau, rìa đường bên phải khá vắng.
- Nhận xét nhãn: Mask buýt còn 98.0% diện tích so với khi không bị che. Box người #3 rộng 45 × 129 px. Người #3 chồng hình lên bánh sau. Trên overlay vẫn thấy chân tách khỏi bánh, nên giữ box người riêng tại vị trí này.
- Cần cải thiện kịch bản: Cho camera tiếp cận theo đường cong và lấy cả thời điểm người nằm ngoài hình chiếu của bánh.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Buýt ở xa hơn một số cảnh khác. Người nhỏ giữa hai bánh, mặt đường có mảng bóng nhưng khó đọc được cường độ mưa.
- Nhận xét nhãn: Mask buýt còn 98.9% diện tích so với khi không bị che. Box người #3 rộng 38 × 115 px. Giữa hai bánh xe, box #3 bám dáng người nhỏ từ đầu xuống chân. Vẫn nhận ra người nên giữ mẫu này.
- Cần cải thiện kịch bản: Giữ khoảng cách hiện tại và tăng độ ướt, đối chiếu phản xạ dưới cùng hướng đèn.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Buýt chiếm phần lớn khung trước tòa nhà có các dải ngang. Người đi qua vùng bánh sau, sát vạch vàng.
- Nhận xét nhãn: Mask buýt còn 97.8% diện tích so với khi không bị che. Box người #3 rộng 52 × 146 px. Người #3 bước ngang vùng bánh sau, hai chân xoè rộng ở đáy box. Thu hẹp box theo thân trên sẽ cắt mất bàn chân.
- Cần cải thiện kịch bản: Lùi camera vài mét để lấy thêm không gian cho xe cùng chiều.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đốm đèn trắng mạnh trên tường đá bên phải. Có mảnh ô tô bên trái buýt và dải xe rất mỏng dưới gầm.
- Nhận xét nhãn: Mask buýt còn 98.9% diện tích so với khi không bị che. Box người #3 rộng 36 × 113 px. Xe con #2 còn 80 × 6 px (2.8%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ. Xe con #17 còn 23 × 29 px (26.5%); giữ box theo phần thấy được.
- Cần cải thiện kịch bản: Đổi vị trí xe con bên trái qua vài khoảng cách để thu được nhiều mức lộ thân xe.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Người đi phía trước nửa sau của buýt. Ô tô đỏ ngoài cùng bên phải bị cắt bởi biên ảnh.
- Nhận xét nhãn: Mask buýt còn 98.7% diện tích so với khi không bị che. Box người #3 rộng 48 × 140 px. Xe con #14 còn 181 × 59 px (96.8%); giữ box theo phần thấy được.
- Cần cải thiện kịch bản: Mở rộng khoảng cách đến giao lộ để thu cả đầu và đuôi xe đỏ.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Vỉa hè trái cắt chéo về phía buýt, người đã ra gần mũi xe bên tường đá, sát bánh trước.
- Nhận xét nhãn: Mask buýt còn 98.1% diện tích so với khi không bị che. Box người #3 rộng 38 × 122 px. Ở sát mũi buýt, box #3 ôm dáng người khá hẹp. Phần thân xe còn lộ bên phải người thuộc mask buýt nên giữ hai nhãn riêng.
- Cần cải thiện kịch bản: Thu chuỗi người từ sau mũi buýt đến khi tách hẳn khỏi nền xe.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có hai người ở phía phải. Một người trước bánh buýt, người áo xanh đứng trên lề, tách khỏi người chính.
- Nhận xét nhãn: Mask buýt còn 97.8% diện tích so với khi không bị che. Box người #3 rộng 48 × 145 px. Box người #7 rộng 53 × 187 px. Giữ cả hai box vì người #3 chồng hình lên bánh trước, còn người #7 đứng tách ra bên phải. Gộp hai người sẽ lấy cả khoảng vỉa hè ở giữa.
- Cần cải thiện kịch bản: Cho người trên lề đi sau buýt một nhịp để tạo ca hai người bị che khác nhau.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Người đi ngay trên vạch vàng bên bánh sau. Hàng rào và đường trống ở bên phải, mưa khó nhận thấy.
- Nhận xét nhãn: Mask buýt còn 98.4% diện tích so với khi không bị che. Box người #3 rộng 53 × 148 px. Bước chân #3 trải ngang vạch đôi trước bánh sau. Giữ chiều rộng box hiện tại để bao cả bàn chân ngoài cùng.
- Cần cải thiện kịch bản: Bổ sung một ô tô di chuyển ở làn xa cạnh hàng rào.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Buýt gần camera, người áo nâu có kích thước lớn ở nửa phải. Nền sáng dưới chân giúp nhìn dáng bước.
- Nhận xét nhãn: Mask buýt còn 98.6% diện tích so với khi không bị che. Box người #3 rộng 52 × 163 px. Chân #3 nổi rõ trên vùng mặt đường sáng, thấp hơn mép gầm xe. Box theo tới bàn chân và giữ được toàn bộ dáng người.
- Cần cải thiện kịch bản: Tăng khoảng cách camera đến người theo từng lượt để có cả dáng người nhỏ.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Đèn tín hiệu đỏ hiện trên nền giao lộ. Người có dáng hẹp giữa sườn buýt, đứng trên vùng mặt đường sáng.
- Nhận xét nhãn: Mask buýt còn 98.8% diện tích so với khi không bị che. Box người #3 rộng 27 × 126 px. Box #3 chỉ rộng 27 px nhưng mask cho thấy dáng người hẹp, từ đầu đến chân. Giữ box theo dáng nhìn thấy.
- Cần cải thiện kịch bản: Thay đổi hướng bước so với camera để so sánh dáng nghiêng và dáng trực diện.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Các dầm phía trên và trụ bên phải tạo cảnh dưới cầu. Người đứng gần bánh trước và còn phân biệt được khỏi gầm.
- Nhận xét nhãn: Mask buýt còn 98.6% diện tích so với khi không bị che. Box người #3 rộng 41 × 128 px. Ở sát bánh trước, mask đỏ theo người từ sườn xe xuống mặt đường. Đường biên còn phân biệt được người với bánh nên giữ cả hai lớp.
- Cần cải thiện kịch bản: Cho buýt tiến thêm về phía trụ để thay đổi phần người xuất hiện trong bóng.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Một xe con ló ra bên trái đuôi buýt, ở gần người đi trên vạch đôi. Bánh sau buýt và người khá rõ.
- Nhận xét nhãn: Mask buýt còn 98.5% diện tích so với khi không bị che. Box người #3 rộng 54 × 154 px. Xe con #2 còn 6 × 2 px (0.1%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ. Xe con #4 còn 129 × 77 px (58.0%); giữ box theo phần thấy được.
- Cần cải thiện kịch bản: Cho xe con tiến ra thêm nửa thân và giữ một frame ở mức che hiện tại.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trụ lớn bên trái chắn đuôi buýt. Người ở bên phải trụ và vẫn sáng dưới đèn hầm.
- Nhận xét nhãn: Mask buýt còn 86.2% diện tích so với khi không bị che. Box người #3 rộng 44 × 137 px. Mép trái mask buýt dừng ngay tại trụ. Giữ box theo phần xe còn thấy bên phải trụ, tránh kéo mép trái tới vị trí ước đoán của đuôi xe.
- Cần cải thiện kịch bản: Dịch quỹ đạo người qua ranh giới bóng trụ, lấy frame hai phía.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Người ở giữa đường trước buýt, phía trên có hệ dầm, bên phải là mặt tiền nhiều tầng. Đèn làm sáng toàn thân người.
- Nhận xét nhãn: Mask buýt còn 98.4% diện tích so với khi không bị che. Box người #3 rộng 49 × 153 px. Cạnh dưới box #3 nằm dưới box buýt vì bàn chân đã ra tới mặt đường. Giữ phần này để box người bao hết bước chân.
- Cần cải thiện kịch bản: Thử một lượt đèn nền yếu hơn ở cùng vị trí dưới dầm.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trụ giữa ảnh chia hình buýt thành hai mảng. Người gần như hòa vào bóng tối trên mặt trụ, rất khó thấy bằng mắt.
- Nhận xét nhãn: Mask buýt còn 66.0% diện tích so với khi không bị che. Box người #3 rộng 53 × 150 px. Trụ cắt mask buýt thành hai mảng vàng trong cùng một box. Cả hai mảng thuộc một xe nên giữ một box buýt, còn vùng trụ ở giữa phải để ngoài mask.
- Cần cải thiện kịch bản: Giữ cảnh tối này và dịch nguồn sáng ngang để tạo một mẫu có đường viền người rõ.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Vạch sang đường hiện rõ trong cảnh tối. Người ở ngay vạch, xe đỏ ló ra phía đầu buýt bên phải.
- Nhận xét nhãn: Mask buýt còn 98.7% diện tích so với khi không bị che. Box người #3 rộng 33 × 117 px. Xe con #2 còn 3 × 3 px (0.2%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ. Xe con #6 còn 57 × 36 px (45.7%); giữ box theo phần thấy được.
- Cần cải thiện kịch bản: Cho người băng ngược chiều trên cùng vạch và thay đổi pha xe đỏ đi qua.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dầm cầu chạy dọc phía trên, người ở gần tim đường. Xe ở nền xa bên trái chỉ là một chấm.
- Nhận xét nhãn: Mask buýt còn 98.7% diện tích so với khi không bị che. Box người #3 rộng 48 × 146 px. Xe con #4 còn 9 × 4 px (100.0%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ.
- Cần cải thiện kịch bản: Đưa xe nền gần camera đến khi có thể phân biệt được dáng xe.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Mảng tối lớn bên trái chắn đuôi buýt. Người sát ranh giới bóng, mặt đường ướt phản sáng ngay bên cạnh.
- Nhận xét nhãn: Mask buýt còn 79.7% diện tích so với khi không bị che. Box người #3 rộng 29 × 131 px. Ở ranh giới sáng tối, mask người vẫn kéo xuống đến bàn chân cạnh mép trụ. Giữ box người hẹp này làm mẫu ở vùng bóng đổ.
- Cần cải thiện kịch bản: Lấy nhiều thời điểm người bước qua ranh giới sáng tối này.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Người chính ở đầu buýt, người thứ hai nhỏ hơn đứng tách biệt sát mép phải trước tòa nhà.
- Nhận xét nhãn: Mask buýt còn 98.0% diện tích so với khi không bị che. Box người #3 rộng 53 × 152 px. Box người #29 rộng 40 × 92 px. Giữ hai box độc lập. Người #3 chồng lên mũi buýt, còn #29 đứng xa hơn ở mép phải và vẫn thấy rõ dáng người.
- Cần cải thiện kịch bản: Đưa người thứ hai gần buýt và lấy lúc hai người chồng hình một phần.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Một cột sáng nằm sát mũi xe bên phải. Người trước bánh sau hơi nhòe, còn các vạch làn nét hơn.
- Nhận xét nhãn: Mask buýt còn 98.2% diện tích so với khi không bị che. Box người #3 rộng 40 × 131 px. Người #3 chồng lên mép bánh sau. Dù ảnh RGB hơi nhòe, mask đỏ vẫn tách dáng người khỏi bánh nên giữ box theo mask.
- Cần cải thiện kịch bản: Thay đổi tốc độ bước và lấy thêm frame lúc bàn chân vừa chạm đất.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Buýt nằm giữa cột đèn bên trái và mảng tường phản sáng bên phải. Người ở trước nửa đầu buýt, có phần xe khác dưới gầm.
- Nhận xét nhãn: Mask buýt còn 98.5% diện tích so với khi không bị che. Box người #3 rộng 38 × 117 px. Xe con #2 còn 81 × 11 px (9.4%); nên lọc khi huấn luyện detector vì phần thấy quá nhỏ.
- Cần cải thiện kịch bản: Đổi góc camera ngang một chút để lộ xe sau gầm trong khi vẫn thấy người.

## Tổng kết cả lô

Cả 30 ảnh đều cho thấy buýt gần ngang đường và người chính ở phía trước, đúng bố cục S-01. Đối chiếu từng instance cho thấy số pixel, hình chữ nhật bao phần nhìn thấy và lớp trong hai mask đều khớp với `objects.json`. Kết quả này kiểm tra tính nhất quán của nhãn mô phỏng. Một ảnh tĩnh không đủ để xác nhận tốc độ, khoảng cách 10–12 m hoặc giá trị mưa 42.

- **Ba vấn đề lặp lại.** Người chính có visibility từ 99,9% đến 100% ở cả 30 ảnh, nên hiếm thấy đúng khoảnh khắc người mới ló ra. Cùng mẫu buýt và cùng góc ngang xuất hiện xuyên suốt. Mặt đường thường bóng nhưng hạt mưa khó thấy, riêng cảnh trong hầm còn chịu tác động mạnh của đèn.
- **Tình huống còn thiếu.** Chỉ hai ảnh có người thứ hai nhìn thấy được. Thiếu trẻ em đi ra từ sau buýt đỗ, cảnh nhiều người và xe đỗ trong ngõ, giờ cao điểm có nhiều vật chồng lên nhau, mưa đêm rõ rệt và sương hoặc ngược sáng.
- **Lần chạy sau.** Chụp ba thời điểm trước, trong và sau khi người vượt mép buýt. Thay đổi góc đỗ, hướng bước và mật độ xe độc lập. Chạy lại cùng một vị trí với hai mức mưa, có cảnh ngoài trời làm đối chứng cho cảnh dưới cầu.

**Số nhãn có pixel nhìn thấy** (đếm theo ảnh): 30 bus, 32 person, 14 car.
