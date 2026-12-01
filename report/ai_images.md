# Ảnh sinh bằng AI

- Model / công cụ: Stable Diffusion XL base 1.0 (`stabilityai/stable-diffusion-xl-base-1.0`, fp16) với VAE `madebyollin/sdxl-vae-fp16-fix`, thư viện diffusers, chạy trên Google Colab GPU T4. Cấu hình: 1024×576 (16:9 như dashcam), 30 bước, guidance 7.0, seed cố định `1700 + 100·nhóm + i`. Script: [scripts/gen_ai_images_colab.py](../scripts/gen_ai_images_colab.py). Dùng theo giấy phép CreativeML OpenRAIL++-M của SDXL. Box tiền gán bằng YOLO11x (COCO) rồi rà và sửa tay từng ảnh (xem mục gán nhãn bên dưới).
- Prompt (ghi các prompt đã dùng): mỗi prompt nhóm được nối thêm hậu tố chung `, photorealistic, wide angle car dashboard camera view, eye level from driver seat, road ahead, realistic proportions, sharp focus`. Negative prompt chung: `cartoon, illustration, painting, anime, 3d render, cgi, deformed body, extra limbs, distorted face, warped wheels, melted car, duplicate, text, watermark, logo, blurry, aerial view, top-down view, fisheye`. So với prompt gợi ý trong SCENARIO.md, tôi viết cụ thể hơn để model đặt đúng vật thể cần gán nhãn (bus, car, person) vào khung hình:
  - G1: `dashcam photo, Vietnamese residential street, a large city bus parked at the curb on the right, a young child stepping out from behind the front of the parked bus into the road, motorbikes parked, daytime overcast`
  - G2: `dashcam photo, Hanoi street at night, heavy rain, raindrops, a pedestrian with umbrella crossing the road in front of the car, wet asphalt with reflections of street lights and shop signs, cars ahead with red tail lights`
  - G3: `dashcam photo, narrow Vietnamese alley in daytime, cars parked along both sides, several people walking, houses with balconies and shop fronts, motorbikes`
  - G4: `dashcam photo, Vietnamese highway in dense morning fog, a bus and cars ahead with lights on, a person standing on the roadside, low visibility, grey atmosphere`
  - G5: `dashcam photo, crowded Vietnamese city street at evening rush hour, a city bus, many cars, pedestrians on the sidewalk and crossing, motorbikes, traffic jam, Ho Chi Minh City`
- Số ảnh sinh ra: 40 (8 ảnh × 5 nhóm)            Số ảnh giữ lại: 30 (loại 10)

  | Nhóm | Giữ | Loại | Lý do loại |
  |---|---:|---:|---|
  | G1 trẻ em sau xe buýt | 7 | 1 | `g1_c06`: viền đen trên/dưới (letterbox), người và xe máy bên trái dính vào nhau |
  | G2 đêm mưa | 6 | 2 | `g2_c02`, `g2_c04`: thấy vô lăng/táp-lô chiếm 1/3 ảnh, không phải góc dashcam |
  | G3 ngõ hẹp | 7 | 1 | `g3_c02`: ô tô bên trái biến dạng, nửa thân lẫn vào vỉa hè |
  | G4 sương mù | 5 | 3 | `g4_c01`, `g4_c05`: góc nhìn trong cabin có vô lăng; `g4_c04`: chỉ có một đốm đèn hậu, không có vật nào gán nhãn được |
  | G5 giờ tan tầm | 5 | 3 | `g5_c01`, `g5_c03`, `g5_c05`: góc nhìn từ trên cao (như camera tòa nhà), không phải dashcam |

  Ảnh giữ được đổi tên theo nhóm: `g1_01`…`g1_07`, `g2_01`…`g2_06`, `g3_01`…`g3_07`, `g4_01`…`g4_05`, `g5_01`…`g5_05`.

- Gán nhãn (`ai_images/boxes.xml`, CVAT for images 1.1, đã mở lại được bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`): 213 box gồm 79 `person`, 117 `car`, 17 `bus`; 56 box bật `occluded`. Cách làm: YOLO11x đề xuất box (ngưỡng 0.30, bỏ box dưới 20×20 px, gộp `truck` vào `car`), sau đó xem từng ảnh và sửa: xóa 13 box trùng hoặc sai (ví dụ box người trùng nửa trên ở g1_01, g3_03, g3_04; xe ba bánh chở hàng ở g5_01 bị nhận là `car`; một bóng đỏ ở mép trái g1_02 bị nhận là người), đổi lớp 1 box (xe van ở g4_04 bị nhận là `bus`), thêm 13 box bị bỏ sót (người đi xe máy ở g1_03, g2_04; người cạnh xe đạp khuất sau cột ở g2_04; xe trong sương ở g2_03, g4_01, g4_03, g4_05; xe van đỏ sau người đi xe máy ở g5_02). Không gán xe máy, xe đạp; người lái xe hai bánh gán `person`. `occluded` bật khi box bị một vật gần hơn che trên 15% diện tích, hoặc bị cột/lan can che.
- Lỗi thường gặp ở ảnh AI:
  - Không làm đúng chi tiết quan trọng nhất của kịch bản: G1 không có ảnh nào có trẻ em bước ra từ sau xe buýt (chỉ có xe buýt, xe máy, người lớn); G4 không có "người đứng ven đường"; G2 chỉ 1/6 ảnh (g2_01) có người cầm ô băng qua đường, còn lại người chỉ đứng trên vỉa hè.
  - Góc nhìn sai: dù có prompt "dashcam", model hay vẽ táp-lô/vô lăng trong cabin (4 ảnh) hoặc góc từ trên cao (3 ảnh G5).
  - Hình học vật thể sai ở chi tiết nhỏ: xe máy và người dính nhau, chân người đi xe máy biến thành cọc (giữa g2_04), xe ở xa trong sương chỉ còn hai đốm đèn nên khó xác định lớp `car` hay `bus` (g4_05).
  - Chữ trên biển hiệu, biển số, bảng điện tử trên xe buýt là chữ vô nghĩa; xe buýt mang kiểu châu Á chung chung (có cả xe hai tầng ở g1_02) chứ không giống xe buýt Hà Nội/TP.HCM.
  - Ảnh "giờ tan tầm" có quá nhiều vật nhỏ ở xa, nhiều cái dưới 20 px nên không gán được; G4 ngược lại có rất ít vật (1–5 box/ảnh).
  - Không có nhãn đi kèm: mọi box phải gán tay hoặc bằng detector rồi sửa, không có mask, depth hay visibility như CARLA.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - Hơn: bối cảnh Việt Nam thật hơn hẳn (nhà ống, dây điện chằng chịt, xe máy đông, vỉa hè buôn bán) trong khi CARLA Town03 là phố kiểu Mỹ/châu Âu; ánh sáng và thời tiết thể hiện rõ (mưa thấy được vệt mưa và phản chiếu đèn ở G2, sương mù dày ở G4), điều mà lô CARLA S-01 không làm được dù cấu hình mưa 42; đa dạng về người (trang phục, mũ bảo hiểm, áo mưa), loại xe và mật độ giao thông, không bị lặp nền như cảnh tường kè đá của CARLA; sinh nhanh, không cần dựng mô phỏng.
  - Kém: không điều khiển được chính xác bố cục (không đặt được trẻ em sau xe buýt, khoảng cách 10–12 m hay góc camera như cấu hình CARLA), nên ca hiếm cần nhất lại khó sinh nhất; không có nhãn tự động, phải gán tay và độ chính xác box phụ thuộc người gán, trong khi CARLA cho box/mask/visibility chính xác từng pixel; vật thể có thể biến dạng hoặc phi vật lý, cần lọc thủ công (loại 25% ảnh); không tái lập theo chuỗi thời gian (mỗi ảnh độc lập, không có frame liên tiếp) và khó kiểm soát phân phối dữ liệu.
  - Kết luận: hai nguồn bổ sung cho nhau. CARLA phù hợp cho ca hình học chính xác có nhãn sẵn (che khuất, khoảng cách), ảnh AI phù hợp để tăng độ đa dạng bối cảnh Việt Nam và thời tiết. Ca "trẻ em lao ra sau xe buýt" nên sinh bằng CARLA (đặt actor đúng chỗ) rồi dùng img2img/ControlNet để đổi phong cách sang đường phố Việt Nam.
