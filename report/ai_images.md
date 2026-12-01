# Ảnh giao thông sinh bằng AI

Bộ ảnh bổ sung góc nhìn dashcam trên đường phố Việt Nam cho S-01. Trong lô CARLA, người chính có visibility từ 99,9% đến 100% ở cả 30 ảnh. Vì vậy nhóm G1 ưu tiên thời điểm trẻ vừa xuất hiện bên mép buýt. G2–G5 thay đổi thời tiết, độ rộng đường và mật độ giao thông.

## Sinh và chọn ảnh

Dùng OpenAI ImageGen tích hợp trong Codex. Công cụ không trả về mã phiên bản model hoặc seed. Đưa ảnh về chiều rộng 960 px, giữ tỉ lệ khung trước khi gán nhãn. Bảng dưới tính trên các ảnh đầu ra của lượt làm bài này.

| Nhóm | Sinh | Giữ | Ghi nhận khi chọn |
|---|---:|---:|---|
| G1 · Trẻ bên xe buýt đỗ | 16 | 5 | Giữ một cảnh che khuất rõ ở `g1_03.png`. Ba cảnh mới ghi thời điểm hai chân đã ra khỏi mép xe, gồm cổng trường, đường chợ và vạch sang đường. |
| G2 · Người sang đường đêm mưa | 5 | 5 | Hạt mưa nổi dưới đèn và mặt đường phản chiếu rõ. Người cầm ô giữa đường tách khỏi nền tốt hơn người lái xe ở xa. |
| G3 · Ngõ hẹp ban ngày | 11 | 5 | Trong `g3_02.png`, ba người đứng hoặc đi ở ba vị trí khác nhau trong ngõ. Cả ba đôi chân đều nhìn thấy trên nền gạch. |
| G4 · Tầm nhìn hạn chế | 5 | 5 | Năm cảnh khai thác sương mù. Xe gần còn đường viền rõ, xe xa nhạt dần. |
| G5 · Giờ cao điểm | 7 | 5 | Ở `g5_03.png`, hai người lái xe ở tiền cảnh tách nhau, phía trước là hàng ô tô và một xe buýt. |
| **Tổng** | **44** | **25** | Loại 19 ảnh, gồm 11 ảnh G1, sáu ảnh G3 và hai ảnh G5. |

## Prompt đã dùng

Ở lượt đầu, ghép nguyên văn tiền tố, nội dung nhóm và hậu tố thành một prompt cho mỗi ảnh. Mỗi nhóm dùng lần lượt năm bối cảnh bên dưới.

Tiền tố: `Single realistic wide landscape photograph from a front-facing vehicle dashcam. Natural perspective, ordinary documentary photography, no timestamps or overlays.`

| Nhóm | Nội dung nhóm |
|---|---|
| G1 | A yellow school bus parked beside the sidewalk outside a Vietnamese school. One schoolchild with a backpack, partly visible behind the parked bus, walks on the sidewalk with an adult. Calm everyday school pickup. |
| G2 | Night in Hanoi during heavy rain. A pedestrian crosses the street; headlight reflections on wet asphalt and visible rainfall. |
| G3 | Daytime in a narrow Vietnamese residential alley, parked cars leave room for several people on foot. |
| G4 | A Vietnamese road in low visibility, fog or low backlight, with a person on the roadside and a bus and cars ahead. |
| G5 | Vietnamese city at evening rush hour; buses, cars, pedestrians and helmeted riders share a congested street. |

Hậu tố có dạng `Setting: <bối cảnh>.` với năm giá trị:

1. `leafy corner, white sedan, eye-level front view`
2. `brick wall and a right-hand bend`
3. `narrow shop houses, straight street`
4. `small roadside market at a junction`
5. `blue awning and a distant apartment block`

**Ảnh bổ sung G1.** `A realistic horizontal forward dashcam photo on a Vietnamese residential street, bus parked at curb seen at an oblique angle. An adult and schoolchild are walking along the sidewalk from behind the bus. The yellow back edge of the bus visibly hides the left half of the child, with their right shoulder, blue school backpack and one shoe emerging at its edge. Both on sidewalk. No overlay.`

**Prompt của bản G1 đã loại vì hướng chân.** `Wide 16:9 documentary dashcam photograph from a stopped vehicle on a quiet Vietnamese residential street in daylight. A parked cream and green school bus is fully in frame in side view. At the rear corner a schoolchild with a red backpack is just stepping into view: the opaque body of the bus hides half of the child's body, with only part of the head, one shoulder and one leg visible beyond the vertical rear edge. Child and bus are large and clear. Simple background with a closed school gate, no other vehicles or people, no overlay.`

**Lượt bổ sung G3.** Dùng tiền tố `Single documentary-style front dashcam frame. Bright daytime in a narrow residential alley in Vietnam. Four adult pedestrians clearly visible in the middle foreground walking between parked cars on both sides. People are large (quarter frame height) with faces seen in profile or from behind. The vehicle is stopped and yielding. Wide horizontal image, no collage, no overlays.` rồi nối lần lượt từng câu:

- `Woman with shopping baskets, man beside a white van, two older neighbors beside a black sedan, leafy brick corner.`
- `A group of adult vendors carrying produce past a silver hatchback in a market alley.`
- `Two adult friends in blue shirts, one man with a handcart, a woman in green, yellow shop houses.`
- `Four adults including an elderly man walking past a blue awning; a taxi and a van parked.`
- `Older couple and two adult neighbors walking out of a garden gate, parked red sedan and white van.`

**Rà hình thể và chọn ảnh cuối.** Rà toàn cảnh và vùng người trong 25 ảnh. Thay ba cảnh G1 có chân sau biến mất ngay tại mép buýt, một cảnh G3 có ca-pô che bàn chân của cả nhóm và một cảnh G5 có hai dáng người lái xe chồng lên nhau. Loại thêm một bản thử G1 vì điểm tiếp đất của giày khó đọc. Ở `g1_03.png`, thân xe che một phần học sinh theo góc nhìn từ phía sau.

- Prompt giữ cho `g5_05.png`: `Photorealistic 16:9 front-facing dashcam frame in a busy Vietnamese city at evening rush hour. Medium-distance view of a compact queue on a broad road, full rear of one red city bus ahead, a few compact cars and a small group of well separated motorcyclists wearing helmets, anatomically realistic riders seated naturally on separate scooters. A few pedestrians wait on the right sidewalk, clearly distinguishable, no overlapping foreground walkers. Natural unstaged documentary image, Vietnamese shop houses, warm sky, sliver of dashboard. No overlay.`
- `g1_02.png` — `Wide horizontal dashcam street photograph, ordinary Vietnamese residential area. A schoolgirl is rounding the far rear corner of a parked small green school bus, emerging directly toward the stopped camera. The bus is parked at an angle; its rear corner overlaps just her far elbow and edge of backpack in the image. Crucial composition: both entire legs and feet occupy unobstructed pavement beside the rear tire; one sole is planted flat and casts a compact contact shadow, the other foot is a half step back. Both shoulders, both wrists, both shoes identifiable. Girl has black hair, white blouse and navy trousers. Seen front three-quarter, mid-distance, natural unposed moment. Bus, child and pavement all in focus. No other people or vehicles. School gate, overcast daylight. No lettering overlays.`
- `g1_04.png` — `Realistic single wide 16:9 photograph taken by a stopped car's forward-facing dashcam in Vietnam. Keep people at medium distance and fully visible head to toe, both arms, hands, knees and shoes individually readable. People occupy separate ground space; physically natural anatomy and grounded contact shadows. No overlay. Quiet market lane, morning, closed shop shutters. A girl with a red schoolbag has just stepped out from behind the far end of a stationary yellow school minibus, now one pace clear of the bus. Photograph her from the rear three-quarter view walking diagonally away. Leave visible pavement between the entire child's silhouette and the vehicle. Entire bus in frame. No other people or vehicles.`
- `g1_05.png` — `Realistic single wide 16:9 photograph taken by a stopped car's forward-facing dashcam in Vietnam. Keep people at medium distance and fully visible head to toe, both arms, hands, knees and shoes individually readable. People occupy separate ground space; physically natural anatomy and grounded contact shadows. No overlay. A cream school bus parked parallel to a curb on a tree lined residential road. A schoolboy has just emerged from behind the parked bus and is approaching a crosswalk, facing toward the camera at a slight diagonal. Both hands hang free, both feet separately visible, knees and shoes face the direction of travel. Clearly separate the silhouette from the rear corner by a small gap. No other people or vehicles.`
- `g3_02.png` — `Realistic single wide 16:9 photograph taken by a stopped car's forward-facing dashcam in Vietnam. Keep people at medium distance and fully visible head to toe, both arms, hands, knees and shoes individually readable. People occupy separate ground space; physically natural anatomy and grounded contact shadows. No overlay. Midday, narrow Vietnamese brick alley, a gray car parked flush to one side and a white compact car farther along the other side. Three adult neighbors on foot at different depths, visibly separated, one near a doorway, another walking away and one walking toward us. Empty hands, entire bodies visible including shoes, distinct strip of pavement between figures and vehicles. A small sliver of dashboard at the bottom well below their feet.`
- `g5_03.png` — `Realistic single wide 16:9 photograph taken by a stopped car's forward-facing dashcam in Vietnam. Keep people at medium distance and fully visible head to toe, both arms, hands, knees and shoes individually readable. People occupy separate ground space; physically natural anatomy and grounded contact shadows. No overlay. Late afternoon Vietnamese rush hour: view down a city street with a queue of cars and an orange city bus, two helmeted riders on separate scooters and pedestrians waiting on the sidewalk. The front riders are spaced far enough apart to see distinct handlebars, footrests and wheels. Pedestrians stand well clear of the vehicles. Everyday traffic, unstaged.`

## Gán nhãn và rà soát

Dùng Ultralytics YOLO11m với trọng số COCO `yolo11m.pt`, ngưỡng tin cậy 0,20 và kích thước suy luận 1280. Script [prelabel_ai.py](../scripts/prelabel_ai.py) ánh xạ `truck` và `car` về `car`, giữ `person`, `bus` và bỏ box có cạnh ngắn dưới 20 px. Rà box trên ảnh RGB, điều chỉnh biên theo phần vật nhìn thấy, bổ sung người bị bỏ sót, bỏ box trùng và bật `occluded` khi có vật che.

Ở bộ 25 ảnh ban đầu, YOLO đề xuất 212 box. Sau khi bỏ 15 và thêm 7, bộ nhãn có 204 box. Gán lại toàn bộ box khi thay ảnh. Ở `g1_02.png` và `g1_05.png`, học sinh ở phía trước thân xe trong ảnh nên gán che khuất cho buýt. [Bộ nhãn cuối](../ai_images/boxes.xml) có 168 box.

| Nhóm | person | car | bus | Tổng box | Có che khuất |
|---|---:|---:|---:|---:|---:|
| G1 | 7 | 2 | 5 | 14 | 4 |
| G2 | 14 | 10 | 0 | 24 | 8 |
| G3 | 18 | 13 | 0 | 31 | 14 |
| G4 | 5 | 10 | 5 | 20 | 4 |
| G5 | 56 | 15 | 8 | 79 | 50 |
| **Tổng** | **100** | **50** | **18** | **168** | **80** |

Ở `g1_01.png`, bỏ box nhận nhầm mép ca-pô là xe con. Ở `g3_03.png`, hạ cạnh dưới box người kéo xe đến đoạn quần còn thấy giữa càng xe và kiện hàng. Ở `g3_01.png`, cùng một xe van trắng nhận hai dự đoán `bus` và `car`; giữ một box `car`. Ở `g4_04.png`, xe van trắng lộ một phần bên trái xe khách cũng gặp lỗi trùng lớp này. Mở lại XML với `python scripts/label_ai.py --resume ai_images/boxes.xml` để xem hoặc sửa.

## So với CARLA

Ảnh AI bổ sung cổng trường, chợ, ngõ có xe đỗ, người đi xe máy và các mức sương, mưa mà bộ CARLA ít thể hiện. Riêng G5 chiếm 79/168 box, phù hợp để thử khả năng phân biệt người đứng sát nhau. Một hạn chế nhìn thấy ngay là số tuyến **32** lặp trên nhiều xe buýt G5. Bố cục G1 cũng dễ trôi sang cảnh trẻ đã đi hẳn ra vỉa hè dù prompt yêu cầu che một phần. Ở G2, vệt mưa và đèn pha làm các vật ở xa khó phân biệt.

CARLA cung cấp mask instance, số pixel và visibility để kiểm tra định lượng, đồng thời có thể giữ nguyên cảnh khi thay đổi một tham số mô phỏng. Với bộ ảnh AI này, mức che khuất được người rà đánh giá từ RGB. Số box là thống kê của bộ nhãn cuối, còn độ chính xác nhận diện cần một bộ đối chứng riêng mới đo được.
