import cv2
import os

#入力データ
input_file = input('入力MP4ファイル名: ').strip().strip('"')
fps = float(input('出力フレームレート: '))
output_file = input('出力ファイル名: ').strip().strip('"')
if not os.path.splitext(output_file)[1]:
    output_file += '.mp4'

cap = cv2.VideoCapture(input_file)
if not cap.isOpened():
    print(f'エラー: {input_file} を開けませんでした。')
    exit(1)

src_fps = cap.get(cv2.CAP_PROP_FPS)
print(f'元動画のフレームレート: {src_fps}fps')

if fps >= src_fps:
    print(f'エラー: 出力fps({fps})が元動画のfps({src_fps})以上です。')
    cap.release()
    exit(1)

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(output_file, fourcc, fps,
                      (int(cap.get(3)), int(cap.get(4))))

frame_idx = 0
written = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    # 元動画の時刻に対応するフレームだけを書き出す
    time_sec = frame_idx / src_fps
    if frame_idx == 0 or int(time_sec * fps) > written - 1:
        out.write(frame)
        written += 1
    frame_idx += 1

cap.release()
out.release()
print(f'{output_file} に {fps}fps で変換しました。({frame_idx}フレーム中 {written}フレーム書き出し)')