# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

Quy ước dùng trong nhận xét: toạ độ box theo `objects.json` (`[x, y, rộng, cao]`, ảnh 960×540). Ngưỡng lọc đề xuất cho cả lô: bỏ box có cạnh ngắn < 20 px hoặc visibility < 0,2; box chạm mép ảnh gắn `truncated`.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Ngã tư rộng giữa nhà gạch đỏ nhiều tầng (trái) và nhà ở có lan can (phải). Trời xám tối nhưng mặt đường được chiếu sáng đều như ban ngày u ám; không thấy hạt mưa, mặt đường chỉ hơi ẩm, có vệt phản chiếu nhỏ dưới gầm xe; không thấy sương. Xe buýt nằm vuông góc với làn, cách khoảng 10 m, đúng kịch bản; một người đi bộ (mẫu đồng phục nâu) bước trước nửa sau xe. Không có xe con phía trước như S-01 yêu cầu, lòng đường trống hoàn toàn. Đạt bố cục, chưa đạt mưa, đêm và mật độ.
- Nhận xét nhãn: Box bus `[224,73,579,242]` sát thân xe, kéo sang phải tới gương chiếu hậu là đúng; mask phủ kín thân. Box person 42×128 sát, vis 1,00. 14/16 đối tượng (11 car, 3 person) có bbox `null`, vis 0: bị che hoàn toàn hoặc ngoài khung nên không xuất box là đúng. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Spawn thêm xe con dẫn trước cùng làn, cách ego 15–20 m (đang thiếu); bật `precipitation_deposits` ≈ 60 và `wetness` ≈ 80 để mặt đường có vũng nước; cho người đi bộ băng chéo về phía camera thay vì đi song song thân xe.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Lỗi spawn rõ: cây thông trên vỉa hè mọc xuyên qua cửa sổ và nóc xe buýt, gốc cây nằm ngay bánh sau, đuôi xe đè lên vỉa hè, đầu xe chạm tường đá bên phải. Người đi bộ đứng sát bánh trước. Mặt đường có vệt phản chiếu đèn đường (ẩm hơn ảnh 01) nhưng không có mưa rơi. Scene có 29 car, 11 person nhưng không ai lọt vào khung. Sai kịch bản: bus không nằm trên lòng đường.
- Nhận xét nhãn: Box bus `[96,52,659,271]` sát, vis 0,94 vì tán cây che phần cửa sổ; mask đã trừ tán lá, hợp lý. Person 48×145 sát, đứng chồng lên bánh trước nhưng vẫn vis 1,00 vì đứng trước xe, đúng. Nhãn đúng nhưng nên loại cả frame vì cảnh phi vật lý (cây xuyên xe) sẽ dạy model sai.
- Cần cải thiện kịch bản: Thêm bước kiểm tra va chạm khi spawn (so bounding box bus với static mesh, cây, tường); spawn bus trên waypoint giữa lòng đường và lùi khỏi lề ≥ 1,5 m; tự động loại frame có bus overlap vật tĩnh.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rất rộng có đèn tín hiệu, cột đèn đường cong, nhà xưởng và giàn thép phía sau. Mặt đường khô, sáng xám đều; có chút mờ sương ở hậu cảnh, không thấy mưa. Bus vuông góc khoảng 10 m, người đi bộ (đàn ông áo nâu) bước sang trái trước khoảng giữa xe. Cả scene chỉ có 7 đối tượng (bus, 5 car, 1 person), quá thưa so với "40 xe, 20 người".
- Nhận xét nhãn: Box bus `[133,75,569,240]` và person 40×120 sát. 5 car đều vis 0 nên không có box, đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Kiểm tra log Traffic Manager vì frame gần như không có actor phụ (có thể spawn thất bại); ở ngã tư nên đặt xe chờ đèn đỏ ở làn đối diện và người chờ ở vạch sang đường.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đuôi xe buýt leo lên vỉa hè bên trái, một thân cây đứng trước che phần đuôi. Người đi bộ (nữ, tóc dài) đứng trên vỉa hè cạnh bánh sau, chưa thực sự băng qua đường. Có một xe con đỏ bật đèn chạy ở xa bên phải, là ảnh hiếm có xe khác trong khung. Đèn đường tạo vệt sáng trên mặt đường ẩm, không có mưa rơi.
- Nhận xét nhãn: Bus vis 0,93 do thân cây che, box `[175,86,533,230]` vẫn bao từ đuôi xe, hợp lý. Person 44×123 sát nhưng chữ nhãn đè lên thân bus, khó đọc. Car 16 (129×39, vis 1,00) sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc cả 4 bánh bus nằm trên lane (không leo vỉa hè); đưa người chính xuống lòng đường để đúng "băng qua"; giữ xe đỏ đi ngang phía sau như mẫu xe khác.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Bus lơ lửng: cả hai bánh hở khỏi mặt đường, thân hơi nghiêng; bus rất gần (rộng 713 px), sát quảng trường lát gạch có chậu hoa bên phải. Người đi bộ đứng trước giữa xe. Sau đầu bus có một khối màu đỏ có cửa kính (x≈700–730, y≈210–250), trông như kiosk hoặc đuôi xe tải nhỏ. Mặt đường ẩm nhẹ, không mưa.
- Nhận xét nhãn: Box bus `[20,25,713,316]` và person 46×156 sát. Car 4 box 77×5, vis 0,01 chỉ là dải mỏng thấy qua gầm bus, nên lọc. Khối đỏ sau đầu bus không có nhãn; nếu là xe đỗ tĩnh của bản đồ thì đang thiếu nhãn `car`, cần kiểm tra và gán tay.
- Cần cải thiện kịch bản: Spawn bus sát mặt đường rồi chạy vài tick vật lý để xe hạ bánh trước khi ghi; kiểm tra khoảng hở bánh và mặt đường; đưa xe đỗ tĩnh của map vào danh sách cần gán nhãn.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Ngã tư khu dân cư: nhà trắng mái đỏ bên phải, tường bê tông và cột đèn bên trái. Bus vuông góc, người đi bộ đi sang phải trước cửa giữa xe. Mặt đường nhựa gần khô, vài vũng phản chiếu nhỏ; hậu cảnh hơi mờ. Không có xe khác (8 car đều vis 0). Đúng bố cục S-01 nhưng lại cùng mẫu người đồng phục nâu.
- Nhận xét nhãn: Box bus `[180,69,628,255]` sát, bao gương; person 44×138 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe con ở làn đối diện hoặc phía sau bus để có tình huống "xe ló ra"; random walker blueprint (giới tính, tuổi, trang phục) thay vì một mẫu.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Đường đôi có dải phân cách, toà nhà gạch đỏ bên phải, đèn tín hiệu và cây bên trái. Một xe Tesla xanh đậm (car 12) ở làn trái sau dải phân cách. Có xe khuất sau bus: thấy ánh đèn đỏ phản chiếu trên mặt đường dưới gầm. Mặt đường ẩm có phản chiếu nhưng không mưa rơi.
- Nhận xét nhãn: Bus `[265,88,554,228]`, person 38×119, car 12 `[0,233,207,71]` (vis 0,94) đều sát; car 12 chạm mép trái ảnh nên cần `truncated`. Car 7 (82×18, vis 0,18) chỉ là phần gầm thấy qua khe giữa hai bánh bus, cao 18 px, nên lọc.
- Cần cải thiện kịch bản: Frame có giá trị cho ca "xe bị bus che"; nên thêm frame xe 7 ló đầu hoặc đuôi ra khỏi bus (vis 0,3–0,6) thay vì chỉ thấy qua gầm.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh trong hầm hoặc gara ngầm: cột bê tông bên trái, tường gạch trắng bên phải bị đèn chiếu chói, sàn loang nước phản chiếu mạnh. Bus chiếm gần hết bề ngang hầm, đuôi chạm cột, gương chạm tường, không hợp lý về không gian. Người đi bộ (nữ, tóc dài) đi cạnh bánh sau. Trong hầm không có mưa, nên không đúng kịch bản "đêm mưa" ngoài trời.
- Nhận xét nhãn: Box bus `[190,68,606,260]` sát, vis 0,99; person 49×138 sát. Car 2 (38×9, vis 0,03) là mảnh xe thấy dưới gầm bus, nên lọc.
- Cần cải thiện kịch bản: Loại waypoint trong hầm/gara khỏi S-01 (lọc vùng có mái che); nếu muốn ca hầm thì tách thành kịch bản riêng.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Đầu xe buýt ngập vào mặt tiền toà nhà trắng bên phải (mũi xe và gương nằm trong tường). Người đi bộ đi sang phải gần cửa trước. Mặt đường có vũng phản chiếu, hậu cảnh toà nhà xa hơi mờ. Không có xe hay người khác trong khung.
- Nhận xét nhãn: Box bus `[107,52,614,275]` bao cả phần gương sát tường; person 43×133 sát. Nhãn không thiếu, nhưng frame lỗi vật lý nên loại khỏi tập train.
- Cần cải thiện kịch bản: Kiểm tra overlap bus với building trước khi ghi; dời bus về giữa đường hoặc giảm góc xoay (ví dụ 60–75° thay vì 90°) để không đâm vào nhà.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong khu ngoại ô có cỏ, cây và nhà gỗ. Đầu bus lấn lên dải cỏ bên phải. Người đi bộ đi trước bánh sau, nửa người nằm trong bóng xe. Mặt đường khô, chiếu sáng đều, không mưa. Scene chỉ có 5 đối tượng (bus, 1 car, 3 person).
- Nhận xét nhãn: Bus `[122,67,604,255]` (vis 0,98) và person 45×129 sát; người chồng lên bánh sau nhưng mask tách đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tránh waypoint trên đường cong hẹp vì bus không vừa chiều ngang; nếu giữ thì cho bus đậu song song làn (đang quay đầu) để đa dạng góc.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường lớn ven khu dân cư có tường gạch, cỏ, cây lá vàng và đèn đường cao. Bus vuông góc, đầu xe sát mép cỏ. Người đi bộ đi sang trái trước cửa giữa. Có lớp sương mỏng sát mặt đường và vệt sáng ẩm, gần với "sương 12" nhất trong lô. Cả scene chỉ có 3 đối tượng.
- Nhận xét nhãn: Bus `[157,78,544,239]` và person 38×115 sát; car 1 vis 0. Không thiếu nhãn.
- Cần cải thiện kịch bản: Mật độ gần bằng 0, cần kiểm tra số actor spawn thành công; thêm người đi bộ trên vỉa hè phải và xe đỗ dọc lề.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Bus rất gần (rộng 680 px, ước khoảng 8 m), chiếm 2/3 khung. Khu chung cư nhiều tầng, dãy gara bên phải. Người đi bộ đi trước bánh sau. Mặt đường khô, hơi mờ sương, không mưa. Scene có 36 đối tượng nhưng chỉ 2 thấy được.
- Nhận xét nhãn: Box bus `[46,32,680,302]` và person 52×146 sát; chữ nhãn person đè lên thân xe. Không thiếu nhãn.
- Cần cải thiện kịch bản: Khoảng cách gần hơn yêu cầu 10–12 m, nên đặt bus theo khoảng cách đo thật tới camera; thêm người thứ hai ló ra từ đuôi xe.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đầu xe buýt đâm vào tường đá chắn đất bên phải; trên tường có quầng đèn pha trắng của xe khuất sau bus. Nhà dân phía xa bên trái. Người đi bộ bước trước nửa phải xe. Mặt đường ướt có phản chiếu, có quầng sương quanh đèn đường.
- Nhận xét nhãn: Bus `[242,94,533,216]` và person 36×113 sát. Car 17 (23×29, vis 0,27) là đầu xe ló ra ở đuôi bus: sát ngưỡng 20×20, nên giữ và gắn `occluded`. Car 2 (80×6, vis 0,03) là dải gầm, nên lọc.
- Cần cải thiện kịch bản: Lùi bus khỏi tường ≥ 2 m; ca xe 17 ló ra ở đuôi bus rất đáng giữ, nên sinh thêm frame xe ló ra nhiều hơn (vis 0,4–0,7).

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Bus vuông góc, người đi bộ đi trước nửa trái. Xe thể thao đỏ (car 14) bật đèn pha bên phải, bị cắt ở mép ảnh. Cột đèn bên trái, tường kè và nhà phía sau. Mặt đường ẩm, phản chiếu ánh sáng dưới gầm, không mưa.
- Nhận xét nhãn: Bus `[130,66,615,263]`, person 48×140 và car 14 `[779,227,181,59]` (vis 0,97) đều sát. Car 14 có x + w = 960, chạm mép phải nên cần gắn `truncated`. Không thiếu nhãn.
- Cần cải thiện kịch bản: Xuất thêm cờ truncated khi box chạm biên; tăng tỉ lệ frame có xe thật trong khung như ảnh này.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đầu xe ép sát tường đá bên phải, gương chạm tường. Người đi bộ đứng ngay trước bánh trước. Mặt đường ướt rõ với vũng phản chiếu, gần với "mưa 42" nhất về mặt đường, nhưng vẫn không có hạt mưa. Scene có 43 đối tượng (nhiều nhất lô) mà chỉ 2 thấy được.
- Nhận xét nhãn: Box bus `[175,86,564,230]` và person 38×122 sát; người chồng lên bánh trước nhưng mask tách đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lùi bus khỏi tường; dù có 43 actor nhưng đều khuất, nên spawn một phần traffic trong vùng nhìn của camera (20–40 m phía trước).

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Bus vuông góc, người chính đứng trước bánh trước. Có người thứ hai (nữ, áo ba lỗ xanh, quần đen) đứng yên trên vỉa hè cạnh ghế đá và thùng rác; trang phục mùa hè giữa đêm mưa là không thực tế. Nhà đá cổ bên trái, công viên bên phải. Mặt đường gần khô.
- Nhận xét nhãn: Bus `[142,61,629,271]`, person 3 (48×145) và person 7 (53×187) đều sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Chọn walker có trang phục mưa (áo khoác, ô) cho S-01; cho người thứ hai bước xuống lòng đường để có ca hai người băng qua.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đường nhiều làn, tường gạch và mái kiểu Á Đông bên phải. Bus hơi nghiêng (đầu xe cao hơn đuôi), như chưa đứng vững trên mặt đường. Người đi bộ đứng sát bánh sau. Mặt đường có mảng ướt loang, sương mỏng ở xa. Cả scene chỉ 3 đối tượng.
- Nhận xét nhãn: Box bus `[139,39,656,298]` và person 53×148 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Cho bus ổn định vật lý vài tick trước khi chụp; tăng mật độ xe và người.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus rất gần (rộng 726 px, lớn nhất lô), gần như kín chiều ngang. Mũi tên rẽ trên mặt đường, hàng rào gỗ và bụi cây bên phải. Người đi bộ đi trước nửa phải. Mặt đường khô, ánh sáng như ban ngày u ám chứ không phải đêm.
- Nhận xét nhãn: Box bus `[102,46,726,292]` và person 52×163 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Khoảng cách dưới 10 m, cần chỉnh lại; giảm cường độ đèn đường / exposure camera để ra cảnh đêm thật.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Bus đứng giữa ngã tư lớn có đèn đỏ, dãy nhà gạch kiểu phố Mỹ. Người đi bộ đứng giữa, quay về phía camera nhiều hơn (box hẹp 27 px). Mặt đường loang ướt có vệt phản chiếu. Đang ở ngã tư đèn đỏ nhưng không có xe nào chờ.
- Nhận xét nhãn: Box bus `[215,80,582,237]` và person 27×126 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe dừng đèn đỏ ở các hướng; cho người đi bộ đi trên vạch sang đường.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu cạn / đường sắt trên cao; đầu xe buýt ngập vào trụ cầu bên phải. Người đi bộ cạnh bánh trước. Mặt đường ẩm. Nhà cổ hai bên đường.
- Nhận xét nhãn: Box bus `[150,63,594,258]` kéo tới x≈744 vì gương ló ra phía bên kia trụ, nên box chứa cả phần trụ; person 41×128 sát. Frame lỗi vật lý, nên loại.
- Cần cải thiện kịch bản: Kiểm tra va chạm với trụ cầu; tránh waypoint ngay dưới cầu cạn.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Ngã tư rộng, đường sắt trên cao phía sau. Một xe Tesla tối màu (car 4) bật đèn pha ló ra từ sau đuôi xe buýt, đúng ca nguy hiểm "xe khuất sau bus". Người đi bộ đi sang phải trước nửa trái xe. Đèn pha tạo vệt sáng trên mặt đường ướt.
- Nhận xét nhãn: Bus `[161,60,687,271]`, person 54×154 và car 4 `[49,234,129,77]` (vis 0,58, bị bus che phần đuôi) đều sát. Car 2 box 6×2, vis 0,00 là nhiễu, xoá.
- Cần cải thiện kịch bản: Ca giá trị nhất lô; sinh thêm chuỗi frame xe ló ra dần (vis 0,2 → 1,0) và người ló ra tương tự.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Hầm hẹp, trụ bê tông lớn bên trái che đuôi bus (bus vis 0,86); bus chắn ngang gần kín hầm, đuôi xe như đâm vào trụ. Người đi bộ trước bánh trước. Góc trái dưới tối đen. Trong hầm không có mưa.
- Nhận xét nhãn: Box bus `[230,74,552,249]` bắt đầu đúng ở mép trụ, sát phần nhìn thấy; person 44×137 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Loại spawn trong hầm khỏi S-01; kiểm tra chiều rộng đường đủ chứa bus nằm ngang.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới kết cấu thép đường sắt trên cao; bên trái công viên có ghế và bụi cây, bên phải nhà gạch có cửa kính. Đầu bus leo lên vỉa hè sát cửa kính. Người đi bộ ở giữa xe. Mặt đường bóng như vừa mưa, phản chiếu rõ. Cả scene chỉ 3 đối tượng.
- Nhận xét nhãn: Box bus `[159,51,683,282]` và person 49×153 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm actor phụ; giữ độ ướt mặt đường của ảnh này làm mức tối thiểu cho cả lô.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Gara/hầm ngầm, một cột bê tông xuyên qua giữa thân xe buýt, lỗi spawn nặng nhất lô. Người đi bộ đứng ngay trước cột. Ánh sáng đèn huỳnh quang trắng, sàn tối, không có mưa.
- Nhận xét nhãn: Bus vis 0,66, box `[109,59,628,274]` bao liền hai phần xe nên chứa cả cột ở giữa (khoảng 1/4 diện tích box không phải bus). Person 53×150 sát. Loại frame này.
- Cần cải thiện kịch bản: Bắt buộc kiểm tra va chạm khi spawn; loại waypoint trong gara.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Cảnh tối và giống đêm thật nhất lô: vạch sang đường phía trước, đảo xoay có cỏ bên phải, xe đỏ (car 6) sau đầu bus bật đèn pha chiếu loang mặt đường. Bus tối, người đi bộ ở nửa phải xe. Sương mỏng ở hậu cảnh. Vẫn không thấy hạt mưa.
- Nhận xét nhãn: Bus `[145,69,547,248]`, person 33×117 và car 6 `[664,235,57,36]` (vis 0,46) sát. Car 2 box 3×3, vis 0,00 là nhiễu, xoá.
- Cần cải thiện kịch bản: Dùng mức sáng của frame này làm chuẩn cho S-01; cho người đi trên vạch zebra thay vì đứng phía sau.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường sắt trên cao, bên trái nhìn sâu vào lối đi dưới cầu. Đầu bus trên vỉa hè sát tường gạch đỏ. Người đi bộ trước giữa xe. Mặt đường ướt có phản chiếu.
- Nhận xét nhãn: Box bus `[211,52,654,279]` và person 48×146 sát. Car 4 box 9×4 (vis 1,00) là xe rất xa trong lối dưới cầu, dưới ngưỡng 20×20 nên lọc.
- Cần cải thiện kịch bản: Lùi bus khỏi vỉa hè; thêm xe ở khoảng 20–40 m để có vật thể cỡ trung bình.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối; tường nhà lớn bên trái che và có vẻ cắt vào đuôi bus (vis 0,80). Người đi bộ đứng ở đuôi xe, trong vùng tối, chỉ thấy nhờ đốm sáng dưới chân. Tường bên phải được chiếu sáng. Là ca khó: người tối, sát tường.
- Nhận xét nhãn: Box bus `[342,78,492,243]` bắt đầu đúng ở mép tường; person 29×131 sát nhưng hẹp. Người khó thấy, nên giữ làm ca khó.
- Cần cải thiện kịch bản: Giữ mức tối này nhưng sửa spawn để bus không cắt vào tường.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Khu chung cư có dãy gara. Người chính đứng sát đầu xe (bánh trước). Người thứ hai (áo kẻ caro, quần jeans) đứng trên vỉa hè xa bên phải. Mặt đường khô, sáng đều. Scene có 38 đối tượng nhưng chỉ 3 thấy được.
- Nhận xét nhãn: Bus `[97,61,670,274]`, person 3 (53×152) và person 29 `[904,207,40,92]` đều sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Cho người thứ hai đi qua đường; tăng đa dạng walker.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có đèn tín hiệu, cây và hàng rào bên trái; cột đèn trắng lớn đứng sát mũi xe buýt, gương chồng lên cột. Người đi bộ đi trước bánh sau. Mặt đường khô.
- Nhận xét nhãn: Box bus `[227,75,598,245]` kéo tới gương (x≈825) nên chứa một dải cột đèn; person 40×131 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lùi bus khỏi cột; thêm xe chờ đèn ở ngã tư.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đầu bus ép vào tường đá chắn đất bên phải, trên tường có quầng đèn pha lớn của xe khuất sau bus; ánh đèn hậu đỏ phản chiếu dưới gầm đuôi xe. Người đi bộ đi trước bánh trước. Vỉa hè trái có cột đèn, nhà và hàng rào phía sau.
- Nhận xét nhãn: Box bus `[275,89,539,226]` và person 38×117 sát. Car 2 (81×11, vis 0,09) chỉ là dải gầm thấy qua khe bánh, nên lọc.
- Cần cải thiện kịch bản: Lùi bus khỏi tường; cho xe 2 ló ra khỏi đầu hoặc đuôi bus để thành ca che khuất có ích.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Bố cục và tài sản lặp lại**: 30/30 ảnh cùng một xe buýt Fuso Rosa sơn "CARLA", cùng góc vuông với làn, khoảng cách 8–12 m (bus rộng 492–726 px), cùng chiều cao camera. Người chính gần như luôn là một mẫu walker đồng phục nâu, cùng dáng đi ngang thân xe; chỉ 2 ảnh (`8a6f0943`, `e04b23dc`) có người thứ hai và cả hai đều đứng yên trên vỉa hè. Model dễ học thuộc "bus trắng sọc xanh + người áo nâu".
  2. **Thời tiết và ánh sáng không đạt S-01**: không ảnh nào thấy hạt mưa rơi; mặt đường chỉ ẩm hoặc có vũng nhỏ; sương 12 gần như không thấy (chỉ `5b7d2bfe`, `659549ba` có chút mờ). Ánh sáng phẳng, đều như ban ngày u ám; chỉ `cac46a37` và `dc597ecd` có không khí đêm thật. 6 ảnh nằm trong hầm hoặc dưới cầu (`40394169`, `aa16401a`, `ba18d40f`, `a126bc19`, `b5167bd2`, `d5f2d73a`), nơi mưa không rơi tới.
  3. **Lỗi spawn vật lý và mật độ sai**: 16/30 ảnh bus xuyên vào cây, tường, cột, nhà, leo vỉa hè hoặc lơ lửng (nặng nhất: `ba18d40f` cột xuyên thân, `097fbf54` cây xuyên xe, `2b359456` xe lơ lửng). Scene có tổng 322 car và 181 person nhưng chỉ 14 car và 32 person có box; trong 14 car đó có 8 box rác (dải gầm hoặc nhiễu: 77×5, 82×18, 38×9, 80×6, 6×2, 3×3, 9×4, 81×11) cần lọc theo ngưỡng cạnh ≥ 20 px và vis ≥ 0,2. "Xe con phía trước" theo kịch bản chỉ thấy rõ ở 5 ảnh.
- Tình huống còn thiếu: người bị bus che một phần (ló ra từ đầu hoặc đuôi xe; hiện người chính luôn vis 1,00); trẻ em và người lớn tuổi; nhóm nhiều người băng qua cùng lúc; người mặc áo mưa, cầm ô; xe máy và người lái xe máy (bối cảnh Việt Nam); xe buýt thành phố cỡ lớn, bus đỗ sát lề hoặc đang chạy thay vì chắn ngang; xe con vượt ra từ sau bus (chỉ có `a3cc7d29` rõ ràng); đèn pha chói ngược camera, giọt mưa trên kính; bus đặt xiên 30–60°, khoảng cách gần 5 m và xa 20 m.
- Đề xuất kịch bản cho lần chạy sau:
  - Thời tiết: giữ `precipitation` 42 nhưng đặt thêm `precipitation_deposits` 50–70, `wetness` 80, `fog_density` 15–25 với `fog_distance` 10–20 m; thêm biến thể mưa to (70–90). Giảm exposure hoặc đèn đường để ra đêm thật, lấy `cac46a37` làm chuẩn độ sáng.
  - Spawn: chỉ dùng waypoint ngoài trời, không mái che, mặt đường đủ rộng; kiểm tra va chạm bus với static mesh và cho vật lý ổn định 1–2 s trước khi ghi; bỏ frame có bus overlap vật tĩnh hoặc hở bánh.
  - Đa dạng: random góc bus 45–90°, khoảng cách 6–20 m, 2–3 blueprint xe buýt; random walker blueprint (tuổi, giới, trang phục mưa) và 1–4 người, có người ló ra từ sau bus với vis 0,2–0,8; luôn có 1 xe dẫn trước và 1 xe ló ra từ sau bus; spawn 30–50% traffic trong vùng nhìn của camera.
  - Nhãn: lọc box có cạnh ngắn < 20 px hoặc vis < 0,2; gắn `truncated` cho box chạm mép; kiểm tra xe đỗ tĩnh của map (như khối đỏ ở `2b359456`) có được gán nhãn hay không.
