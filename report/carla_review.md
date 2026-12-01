# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, đèn đường chiếu từ phía sau xe buýt tạo vầng sáng trên nóc. Mặt đường khô, không thấy vệt mưa hay vũng nước dù S-01 yêu cầu mưa 42. Xe buýt Rosa nằm ngang giữa ngã tư rộng, người đi bộ (áo kaki) đi ngang ngay trước bánh sau, thấy trọn người. Không có xe con nào trong khung hình, trong khi kịch bản yêu cầu một xe con phía trước và tới 40 xe. Đúng ý chính S-01 (bus chắn ngang, người băng qua) nhưng sai phần thời tiết và mật độ.
- Nhận xét nhãn: Box bus [224,73,579,242] sát thân xe; mép phải kéo tới gương chiếu hậu (x≈802) nên rộng hơn thân xe khoảng 30 px, vẫn hợp lệ vì gương là phần nhìn thấy. Box và mask person khít, vis 1.0. 14 xe còn lại có bbox null (ngoài khung hoặc khuất hẳn), đúng là không vẽ. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Tăng độ ướt mặt đường (wetness ≥ 60, precipitation_deposits ≥ 50) để mưa thấy được. Spawn xe con dẫn đầu lệch làn 1–2 m so với trục camera để nó lộ ra một phần thay vì nằm khuất sau buýt.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, đèn đường sáng phía trên. Mặt đường có vệt phản chiếu nhẹ nhưng không thấy mưa rơi. Bên phải là tường kè đá, bên trái là cây thông. Xe buýt nằm ngang sát tường, người đi bộ ở đầu xe phía phải, đi về phía tường, tức là đi vào chỗ không có lối đi. Một gốc cây lộ ra dưới gầm xe. Bus đặt quá gần tường, kém hợp lý so với cảnh đường thật.
- Nhận xét nhãn: Bus vis 0.94: tán cây che góc trên bên trái, mask cắt đúng phần lá che. Box bus [96,52,659,271] gồm cả gương phải. Person [620,207,48,145] khít, vis 1.0. 39 vật còn lại đều bbox null. Phần tối dưới gầm là gốc cây, không phải người, nên không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc vị trí spawn bus cách mép đường/tường ≥ 2 m. Cho người đi bộ hướng về vỉa hè bên kia thay vì vào tường. Thêm hiệu ứng mưa (hạt mưa trên ống kính) vì cảnh này đang giống đêm khô.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Đêm, ngã tư lớn có đèn tín hiệu và cột đèn hai bên, nhà nền xa. Đường khô, sáng đều, không thấy mưa. Bus nằm ngang trên vạch dừng, người đi bộ đi qua ngay giữa thân xe, thấy trọn người. Không có xe nào khác dù là ngã tư. Đúng bố cục S-01 nhưng cảnh trống và không đạt điều kiện mưa.
- Nhận xét nhãn: Box bus [133,75,569,240] và person [394,210,40,120] đều sát vật. Ảnh chỉ có 7 actor trong objects.json, ít so với yêu cầu 40 xe + 20 người. Không thấy vật thiếu nhãn.
- Cần cải thiện kịch bản: Ngã tư nên có xe chờ đèn: spawn 2–4 xe ở các nhánh trong bán kính 30 m quanh camera. Bật mưa rơi và tăng wetness để có phản chiếu đèn tín hiệu trên mặt đường.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đêm, đường có phản chiếu nhẹ. Thân cây lớn trên vỉa hè bên trái che đuôi xe buýt. Người đi bộ đứng giữa thân cây và đuôi xe buýt (bên trái), sát mép xe. Có một xe con màu xanh ở bên phải phía xa. Cảnh này cùng vị trí tường kè đá với 097fbf54, 659549ba, 6b3f55f3, 72f550e0, f49a4e3a.
- Nhận xét nhãn: Bus vis 0.93, mask cắt đúng phần thân cây che. Person [264,200,44,123] sát. Car #16 [774,227,129,39] khít, vis 1.0, nên giữ. Box bus kéo tới gương (x≈707), hợp lệ.
- Cần cải thiện kịch bản: Giữ ảnh này làm ca che khuất bởi cây. Đổi vị trí spawn (điểm khác của Town03 hoặc bản đồ khác) vì cảnh tường kè đá xuất hiện ít nhất 6/30 ảnh, nền bị lặp.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Đêm, khu quảng trường có chậu hoa và lát gạch bên phải, nhà cao tầng phía xa. Bus rất gần (box rộng 713 px, gần 3/4 khung), người đi bộ đứng ngay giữa trước thân xe. Đường khô. Vật đỏ sau đầu xe là ki-ốt bán hàng, không phải xe. Khoảng cách bus gần hơn mức 10–12 m của kịch bản.
- Nhận xét nhãn: Box bus [20,25,713,316] sát; person [409,205,46,156] sát. Car #4 [444,295,77,5] chỉ là một dải 5 px lộ dưới gầm buýt, vis 0.012: nên lọc (dưới ngưỡng 20 px và visibility quá thấp).
- Cần cải thiện kịch bản: Giới hạn khoảng cách bus ở 10–12 m như kịch bản (ảnh này nhìn như < 8 m). Đặt ngưỡng lọc nhãn: bỏ box có visibility < 0.1 hoặc cạnh < 20 px.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đêm, khu dân cư có nhà mái đỏ bên phải, tường rào bên trái. Đường khô, không thấy mưa. Bus nằm ngang ở giao lộ, người đi bộ đứng trước cửa xe, gần đầu xe. Không có xe nào khác trong khung. Bố cục đúng S-01, thiếu mưa và mật độ.
- Nhận xét nhãn: Box bus [180,69,628,255] gồm gương phải, sát. Person [560,208,44,138] khít. 10 xe còn lại bbox null. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đổi tư thế người: hiện người luôn ở trước bus và thấy 100%. Nên thêm frame người đang bước ra từ sau đầu xe (thấy 30–60%).

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Đêm, đèn đỏ phản chiếu xuống đường dưới gầm buýt (đèn hậu của xe phía sau). Tòa nhà gạch đỏ bên phải, cây và cột đèn bên trái. Có xe con màu xanh trên làn trái. Người đi bộ trước thân xe. Đây là một trong số ít ảnh có xe khác thấy rõ, gần với mật độ kịch bản hơn.
- Nhận xét nhãn: Car #12 [0,233,207,71] vis 0.94, bị cắt ở mép trái: giữ và đánh dấu truncated. Car #7 [428,283,82,18] chỉ thấy qua khe dưới gầm buýt, vis 0.18: giữ được nếu muốn dạy ca che khuất nặng, nếu không thì lọc. Box bus và person sát vật.
- Cần cải thiện kịch bản: Đây là kiểu frame nên có nhiều hơn: có xe con thấy rõ. Có thể đặt thêm 1–2 xe đỗ ven đường ở mỗi điểm spawn.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Trong hầm/đường chui có đèn huỳnh quang, tường gạch men trắng bên phải, cột bê tông bên trái. Mặt đường có vũng nước phản chiếu rõ, nhưng trong hầm không thể có mưa rơi nên điều kiện "đêm mưa" không kiểm chứng được. Người đi bộ ở đuôi xe buýt bên trái, có đèn hậu đỏ hắt ra từ phía sau buýt.
- Nhận xét nhãn: Box bus [190,68,606,260] sát, vis 0.99. Person [272,208,49,138] sát. Car #2 [240,286,38,9] vis 0.03 là xe dẫn đầu lộ dưới gầm buýt: nên lọc.
- Cần cải thiện kịch bản: Loại các điểm spawn trong hầm/đường chui khỏi kịch bản mưa (hoặc tách thành kịch bản riêng "hầm, ánh sáng nhân tạo"), vì mưa không thể hiện ở đây.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Đêm, phố có nhà trắng nhiều cục nóng điều hòa bên phải, đường khô. Bus nằm ngang, người đi bộ ở phía đầu xe (bên phải) đi về giữa đường. Không có xe hay người khác. Hợp S-01 về bố cục, không đạt mưa và mật độ.
- Nhận xét nhãn: Box bus [107,52,614,275] và person [506,209,43,133] sát. Không có vật nhỏ hoặc thiếu nhãn.
- Cần cải thiện kịch bản: Thêm người đi bộ phụ trên vỉa hè bên phải (kịch bản cho 20 người nhưng ảnh không có ai ngoài người chính).

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đêm, khu ngoại ô đường cong có thảm cỏ, cây và nhà gỗ. Đường khô. Bus đặt trên đoạn cong, người đi bộ ở trước bánh sau bên trái. Không có xe khác. Cảnh ngoại ô ít xe nên thiếu xe con dẫn đầu như kịch bản.
- Nhận xét nhãn: Box bus [122,67,604,255] sát, gồm gương. Person [318,210,45,129] sát. Chỉ có 5 actor trong file, rất thưa.
- Cần cải thiện kịch bản: Bỏ đoạn cong: xe buýt nằm ngang trên khúc cua ngoại ô không hợp lý. Ưu tiên đoạn thẳng trong đô thị có vỉa hè.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đêm, đèn đường cao bên trái, tường gạch và cây khô bên phải. Mặt đường có vệt sáng nhưng không thấy mưa. Người đi bộ ở phía đầu xe. Chỉ có 3 actor, không thấy xe nào khác.
- Nhận xét nhãn: Box bus [157,78,544,239] và person [479,212,38,115] sát. Person cao 115 px, gần cỡ nhỏ nhất trong lô, vẫn dễ thấy.
- Cần cải thiện kịch bản: Mật độ quá thấp (3 actor so với 40 xe + 20 người yêu cầu). Kiểm tra lại cấu hình Traffic Manager, có thể spawn bị lỗi va chạm nên thiếu xe.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Đêm, phố cao tầng có ban công bên phải. Bus rất gần (box rộng 680 px), người đi bộ ở trước bánh sau bên trái, đang đi về giữa. Mặt đường khô. Không có xe khác. Khoảng cách bus gần hơn mức 10–12 m.
- Nhận xét nhãn: Box bus [46,32,680,302] sát; person [242,204,52,146] sát. 34 actor khác bbox null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc khoảng cách bus như 2b359456. Thêm vài người đi bộ nền trên vỉa hè phố cao tầng để cảnh bớt trống.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đêm, tường kè đá bên phải có vệt đèn pha rất sáng, cây và nhà bên trái. Đường hơi ướt. Một xe con nhỏ ở xa bên trái, người đi bộ ở đầu xe buýt. Cùng vị trí tường kè với 097fbf54 và f49a4e3a.
- Nhận xét nhãn: Car #17 [222,235,23,29] vis 0.27, nhỏ và ở xa: sát ngưỡng 20 px, đề xuất lọc. Car #2 [256,284,80,6] vis 0.028 là dải 6 px dưới gầm: lọc. Box bus và person sát.
- Cần cải thiện kịch bản: Đèn pha hắt lên tường tạo vùng chói lớn mà không thấy xe nào: nên cho xe đó lộ ra trong khung, hoặc dùng làm ca ngược sáng có ghi chú.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Đêm, tường kè đá bên phải, cột đèn bên trái. Có xe con màu xanh bên phải, đèn pha bật. Người đi bộ giữa thân xe buýt. Đường hơi ướt, không thấy mưa rơi. Ảnh có xe khác thấy rõ nên sát kịch bản hơn trung bình lô.
- Nhận xét nhãn: Car #14 [779,227,181,59] vis 0.97, bị cắt ở mép phải: giữ, đánh dấu truncated. Bus và person sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ. Vị trí tường kè đá lặp lại: đổi điểm spawn để tăng đa dạng nền.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đêm, tường kè đá bên phải, cây bên trái, đèn đường. Người đi bộ đứng sát đầu xe buýt (phải), một phần chồng lên thân xe trong ảnh. Đường có vũng phản chiếu nhẹ. Gần như trùng cảnh với 097fbf54.
- Nhận xét nhãn: Box person [650,211,38,122] chồng một phần lên box bus nhưng mask tách đúng. Bus vis 0.98. 41 actor khác bbox null. Bóng dưới gầm là bánh xe, không thiếu nhãn.
- Cần cải thiện kịch bản: Ảnh gần như trùng 097fbf54: lọc bớt một trong hai, hoặc tăng khoảng cách giữa các frame khi ghi (ví dụ mỗi 2 s).

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Đêm, công viên với ghế đá, thùng rác, hàng cây xanh bên phải, nhà gạch bên trái. Có hai người: người chính (#3) ở đầu xe buýt và một phụ nữ (#7) đứng trên vỉa hè phải, mặc áo ba lỗ, không hợp đêm mưa. Đường khô.
- Nhận xét nhãn: Person #7 [759,187,53,187] vis 1.0 khít; person #3 [604,207,48,145] khít. Bus sát. Đủ nhãn.
- Cần cải thiện kịch bản: Gán trang phục mưa (áo mưa, ô) cho người đi bộ khi có mưa. Ảnh này có người phụ nên tốt cho đa dạng.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đêm, đường thẳng với tường gạch bên phải, cây phía xa. Mặt đường có vệt phản chiếu, mưa không rõ. Người đi bộ ở bánh sau bên trái, bus gần (rộng 656 px). Chỉ 3 actor.
- Nhận xét nhãn: Box bus [139,39,656,298] gồm gương, sát. Person [278,206,53,148] sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Mật độ quá thấp. Thêm xe đỗ ven tường gạch và xe đi ngược chiều.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Đêm, đường có mũi tên rẽ, hàng rào gỗ và bụi cây bên phải. Bus gần, chiếm gần cả chiều ngang. Người đi bộ trước bánh trước. Đường khô, không có xe khác.
- Nhận xét nhãn: Box bus [102,46,726,292] sát; mép phải kéo tới gương (x≈827). Person [530,205,52,163] khít, cao nhất lô (163 px), tức gần camera hơn.
- Cần cải thiện kịch bản: Khoảng cách người–camera dao động hẹp (box cao 113–163 px trong cả lô). Thêm frame người ở xa (60–80 px) và rất gần (> 250 px).

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Đêm, ngã tư có đèn đỏ ở cả hai phía, nhà gạch nhiều tầng hai bên. Bus nằm trên vạch đi bộ. Mặt đường có vài vũng phản chiếu. Người đi bộ ở giữa, quay nghiêng nên rất mảnh. Không có xe nào chờ đèn đỏ, không hợp lý.
- Nhận xét nhãn: Person [501,210,27,126] chỉ rộng 27 px (dáng nghiêng), box vẫn sát mask. Bus [215,80,582,237] sát.
- Cần cải thiện kịch bản: Ngã tư đèn đỏ phải có xe dừng chờ: spawn xe ở các làn dừng. Giữ ảnh vì người nghiêng mảnh là ca khó tốt.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu cạn có trụ lớn phía sau đầu xe buýt, nhà cũ hai bên. Mặt đường sáng, có vệt ướt. Dưới cầu nên mưa rơi khó thấy. Người đi bộ ở đầu xe phía phải.
- Nhận xét nhãn: Box bus [150,63,594,258] sát; chữ "bus #1" bị chồng lên kết cấu cầu nhưng không ảnh hưởng nhãn. Person [583,209,41,128] sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Hạn chế spawn dưới cầu cạn cho kịch bản mưa (6/30 ảnh nằm dưới cầu hoặc trong hầm).

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Đêm, đường sắt trên cao phía sau, đèn đỏ ở xa. Mặt đường loang ướt. Xe con màu xanh ở trái, nửa khuất sau đuôi buýt. Người đi bộ trước bánh sau. Đúng tinh thần S-01 hơn trung bình: có xe con bị buýt che một phần.
- Nhận xét nhãn: Car #4 [49,234,129,77] vis 0.58: giữ, bật occluded. Car #2 [307,294,6,2] vis 0.001, chỉ 6×2 px: phải lọc. Bus và person sát.
- Cần cải thiện kịch bản: Giữ ảnh này. Nên có thêm frame xe con nửa khuất như car #4.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm có đèn huỳnh quang, tường bê tông bên trái che đuôi xe buýt. Đường tối, không thể có mưa. Người đi bộ ở đầu xe phía phải.
- Nhận xét nhãn: Bus vis 0.86 do tường che đuôi; box bắt đầu đúng ở mép tường (x=230). Person [574,208,44,137] sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Như 40394169: loại hầm khỏi kịch bản mưa đêm, hoặc gắn tag riêng "tunnel".

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới đường sắt trên cao có dầm thép, ghế đá và hàng cây bên trái, mặt kính cửa hàng bên phải. Mặt đường có phản chiếu. Người đi bộ giữa thân xe. Chỉ 3 actor.
- Nhận xét nhãn: Box bus [159,51,683,282] sát, mép phải tới gương. Person [485,206,49,153] sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm người đi bộ trên vỉa hè cạnh cửa hàng; mật độ thấp.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trong bãi đỗ/đường hầm tối, một trụ bê tông lớn che giữa thân xe buýt. Người đi bộ đứng ngay trước trụ, gần như hòa vào bóng tối. Đây là ca che khuất mạnh nhất lô.
- Nhận xét nhãn: Bus vis 0.66, mask tách đúng hai nửa hai bên trụ, còn box [109,59,628,274] là một box duy nhất trùm qua trụ, đúng quy ước "mỗi vật một box". Person [304,207,53,150] sát, vis 1.0 dù người rất tối.
- Cần cải thiện kịch bản: Giữ làm ca khó (che khuất + tối). Nên có phiên bản ngoài trời của ca này, ví dụ cột đèn hoặc biển quảng cáo che bus.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Đêm tối, khu dân cư thấp tầng, có vạch đi bộ trước xe buýt và đảo cỏ bên phải. Có xe con sau đầu xe buýt bên phải, đèn pha sáng. Người đi bộ ở đầu xe, chưa bước vào vạch. Mặt đường tối, không thấy mưa.
- Nhận xét nhãn: Car #6 [664,235,57,36] vis 0.46: giữ, bật occluded. Car #2 [294,283,3,3] vis 0.002, 3×3 px: phải lọc. Bus và person sát.
- Cần cải thiện kịch bản: Vạch đi bộ là đúng ngữ cảnh: nên cho người đi trên vạch. Tăng ánh sáng đường một chút vì cảnh tối hơn hẳn các ảnh khác.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường sắt trên cao, cột thép bên trái, nhà cũ bên phải. Mặt đường loang ướt. Một xe con rất nhỏ ở xa bên trái. Người đi bộ giữa thân xe.
- Nhận xét nhãn: Car #4 [113,230,9,4] vis 1.0 nhưng chỉ 9×4 px: lọc vì quá nhỏ. Bus [211,52,654,279] sát, gồm gương. Person [482,209,48,146] sát.
- Cần cải thiện kịch bản: Spawn thêm xe ở cự ly 15–40 m để có xe kích thước trung bình, thay vì chỉ có xe rất xa.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối. Khối tường tối bên trái che đuôi xe buýt, tường kè bên phải. Người đi bộ đứng sát mép tường, áo tối, gần như hòa vào thân xe; chỉ thấy rõ nhờ đèn chiếu dưới chân. Mặt đường có phản chiếu ướt.
- Nhận xét nhãn: Bus vis 0.80 do tường che; box bắt đầu từ mép tường (x=342). Person [383,209,29,131] sát mask, vis 1.0 nhưng độ tương phản rất thấp. Nên giữ, đây là ca khó thật.
- Cần cải thiện kịch bản: Giữ làm ca khó ánh sáng yếu. Nhãn vis 1.0 không phản ánh độ khó do tương phản thấp, nên thêm thuộc tính độ sáng/contrast vào nhãn.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Đêm, phố cao tầng có tòa nhà cong bên phải. Người chính đi ra từ đầu xe buýt (phải), một người phụ (#29) đi trên vỉa hè phải. Đường khô.
- Nhận xét nhãn: Person #29 [904,207,40,92] vis 1.0 khít; person #3 [665,206,53,152] khít. Bus sát. Đủ nhãn.
- Cần cải thiện kịch bản: Tốt cho đa dạng (2 người). Nên tăng tỷ lệ frame có người phụ, hiện chỉ 2/30 ảnh.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Đêm, ngã tư có đèn tín hiệu và cột đèn trắng, cây lớn bên trái. Mặt đường hơi sáng ướt. Người đi bộ đi qua giữa thân xe. Không có xe nào khác ở ngã tư.
- Nhận xét nhãn: Box bus [227,75,598,245] gồm gương phải, sát. Person [404,209,40,131] sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe chờ ở ngã tư; đổi người đi bộ (khác asset, khác trang phục) vì người chính trông giống nhau ở hầu hết ảnh.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đêm, tường kè đá bên phải với vệt đèn pha chói, cột đèn và nhà bên trái. Mặt đường có phản chiếu. Người đi bộ ở đầu xe buýt (phải). Lại là vị trí tường kè đá.
- Nhận xét nhãn: Car #2 [295,278,81,11] vis 0.094 là xe dẫn đầu lộ dưới gầm buýt, chỉ 11 px cao: lọc. Bus và person sát.
- Cần cải thiện kịch bản: Vị trí tường kè trùng nhiều ảnh: đổi điểm spawn. Cho xe dẫn đầu lệch làn để không nằm khuất sau buýt.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: (1) Mưa không thấy được: không có vệt mưa, giọt nước trên ống kính hay mặt đường ướt rõ ở đa số ảnh, trong khi S-01 yêu cầu mưa 42; 6 ảnh còn nằm trong hầm hoặc dưới cầu cạn (40394169, aa16401a, ba18d40f, a126bc19, b5167bd2, d5f2d73a) nên mưa không thể hiện được. (2) Mật độ giao thông thấp hơn nhiều so với yêu cầu: chỉ 5/30 ảnh có xe con thấy rõ (1ec8b76a, 3c3a5540, 6b3f55f3, a3cc7d29, cac46a37), xe con "phía trước" (car #2) luôn nằm khuất sau buýt và chỉ lộ một dải vài pixel (vis 0.001–0.09, ví dụ a3cc7d29, cac46a37, 659549ba), và chỉ 2/30 ảnh có người phụ. (3) Bố cục lặp lại: cùng xe buýt Rosa nằm vuông góc, cùng người đi bộ chính trông giống nhau, luôn ở trước buýt và thấy 100% (vis 1.0 ở cả 30 ảnh), box người cao 113–163 px; nền tường kè đá lặp ở ít nhất 6 ảnh (097fbf54, 1ec8b76a, 659549ba, 6b3f55f3, 72f550e0, f49a4e3a).
- Tình huống còn thiếu: Không có frame nào người chính bị buýt che một phần (bước ra từ sau xe), là ca nguy hiểm nhất của kịch bản; không có người khuất sau buýt lộ ra; không có xe con dẫn đầu thấy rõ; không có người mặc áo mưa/che ô; không có trẻ em; không có xe máy (bối cảnh Việt Nam); không có bus chéo hoặc bus dừng đúng làn; không có ban ngày/ngược sáng/sương để đối chứng.
- Đề xuất kịch bản cho lần chạy sau: Giữ S-01 nhưng sửa: bật mưa rơi rõ (precipitation 60–80, precipitation_deposits ≥ 50, wetness ≥ 60) và thêm giọt nước trên ống kính; loại điểm spawn trong hầm và dưới cầu; spawn bus song song làn đường (đỗ ở trạm) hoặc chéo 30–60° thay vì luôn vuông góc; random vị trí người chính dọc thân buýt và theo thời gian để có frame người lộ 20%, 50%, 80% khi bước ra; đổi ngẫu nhiên asset người (≥ 5 loại, có trẻ em, có áo mưa); spawn xe dẫn đầu lệch làn 1–2 m và kiểm tra Traffic Manager để đạt mật độ thực tế; lấy frame cách nhau ≥ 2 s và trên ≥ 2 bản đồ (Town03 + Town10HD) để giảm nền lặp. Khi xuất nhãn, lọc box có visibility < 0.1 hoặc cạnh < 20 px và gắn cờ occluded khi visibility < 0.7.
