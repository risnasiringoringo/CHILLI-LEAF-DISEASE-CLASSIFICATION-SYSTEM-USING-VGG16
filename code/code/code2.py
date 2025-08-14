import os
import cv2
import time
import requests
import tensorflow as tf
import numpy as np
from datetime import datetime

# === Konfigurasi ===
MODEL_PATH = "/home/Timbul/TA/CNN VGG16-pest-99.02.h5"  # Path ke model machine learning pada Raspberry Pi
SERVER_URL = "http://192.168.43.40:8000/api/upload"  # URL server untuk HTTP POST
CAMERA_IMAGE_PATH = "leaf_image.jpg"  # Path untuk menyimpan gambar sementara
CLASS_NAMES = ["Kuning", "Layu", "Keriting", "Sehat"]  # Daftar kelas deteksi

# === Memuat Model ===
def load_model():
    print("[INFO] Loading model...", end="\r")  # Clear previous line in terminal
    if not os.path.exists(MODEL_PATH):
        print(f"[ERROR] Model file not found at {MODEL_PATH}")
        return None
    model = tf.keras.models.load_model(MODEL_PATH)
    print("[INFO] Model loaded successfully.")
    return model

# === Mengambil Gambar Menggunakan libcamera ===
def capture_image():
    print("[INFO] Capturing image...", end="\r")  # Clear previous line in terminal
    os.system(f"libcamera-jpeg -o {CAMERA_IMAGE_PATH} --width 640 --height 480")
    if not os.path.exists(CAMERA_IMAGE_PATH):
        print("[ERROR] Image capture failed!")
        return None
    print("[INFO] Image captured and saved to:", CAMERA_IMAGE_PATH)
    return CAMERA_IMAGE_PATH
    


# === Preprocessing Gambar untuk Akurasi Lebih Baik ===
def preprocess_image(image_path):
    print("[INFO] Preprocessing image for better accuracy...", end="\r")
    image = cv2.imread(image_path)
    if image is None:
        print(f"[ERROR] Failed to load image from {image_path}")
        return None
    # Peningkatan Kualitas Gambar: Mengubah kontras atau penajaman bisa dilakukan di sini
    # Resize dan normalisasi
    image_resized = cv2.resize(image, (128, 128))  # Sesuaikan dengan ukuran input model
    image_array = np.expand_dims(image_resized, axis=0) / 255.0  # Normalisasi ke rentang [0, 1]
    return image_array

# === Melakukan Prediksi dengan Model ===
def predict_image(model, image_array):
    print("[INFO] Running prediction...", end="\r")
    prediction = model.predict(image_array)
    result_index = np.argmax(prediction, axis=1)[0]
    confidence = np.max(prediction)
    result = CLASS_NAMES[result_index]

    print(f"[INFO] Prediction result: {result} (Class Index: {result_index}), Confidence: {confidence:.2f}")
    return result, confidence

# === Mengirimkan Data ke Server ===
def send_to_server(image_path, prediction, confidence):
    print("[INFO] Sending data to server...", end="\r")
    try:
        # Penjelasan tambahan berdasarkan prediksi
        if prediction == "Layu":
            description = "Tingkatkan drainase (pengairan) tanah untuk mencegah kelembapan berlebih."
        elif prediction == "Keriting":
            description = "Semprot tanaman dengan insektisida alami untuk mengatasi hama."
        elif prediction == "Kuning":
            description = "Berikan pupuk NPK atau pupuk mikro untuk mengatasi kekurangan nutrisi."
        elif prediction == "Sehat":
            description = "Daun sehat."
        else:
            description = "Tidak ada rekomendasi khusus."

        # Tambahkan confidence ke dalam deskripsi
        description += f" (Confidence: {confidence:.2f})"

        with open(image_path, 'rb') as image_file:
            files = {"image": image_file}
            data = {
                "name": prediction,
                "description": description,
            }
            response = requests.post(SERVER_URL, files=files, data=data)

        if response.status_code < 300:
            print("[INFO] Data successfully sent to server.")
        else:
            print(f"[ERROR] Failed to send data. Status code: {response.status_code}, Response: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Request failed: {e}")


# === Menampilkan Output di Terminal ===
def print_to_terminal(message):
    print(message)  # Tampilkan pesan di terminal

# === Main Program ===
def main():
    model = load_model()
    if model is None:
        print("[ERROR] Model failed to load. Exiting program.")
        return

    last_capture_time = time.time()  # Menyimpan waktu pengambilan gambar terakhir

    while True:
        try:
            # Ambil gambar setiap 1 menit
            current_time = time.time()
            if current_time - last_capture_time >= 100:  # 1 menit = 100 detik
                # Ambil gambar
                image_path = capture_image()
                if image_path is None:
                    print_to_terminal("[ERROR] Failed to capture image. Skipping.")
                    time.sleep(50)  # Memberi waktu untuk debugging
                    continue

                # Preprocessing gambar untuk meningkatkan akurasi
                image_array = preprocess_image(image_path)
                if image_array is None:
                    print_to_terminal("[ERROR] Image preprocessing failed. Skipping.")
                    time.sleep(2)  # Memberi waktu untuk debugging
                    continue

                # Prediksi gambar
                prediction, confidence = predict_image(model, image_array)

                # Jika kepercayaan terlalu rendah, kita bisa membatalkan pengiriman
                if confidence < 0.7:  # Misalnya, hanya kirim jika kepercayaan > 70%
                    print_to_terminal("[WARNING] Confidence is too low, skipping data send.")
                    continue

                # Kirim hasil ke server
                send_to_server(image_path, prediction, confidence)

                # Kirim hasil prediksi ke terminal
                print_to_terminal(f"[INFO] Prediction: {prediction}, Confidence: {confidence:.2f}")

                # Simpan waktu pengambilan gambar terakhir
                last_capture_time = current_time

            # Menunggu 1 menit setelah pengambilan gambar selesai
            print_to_terminal("[INFO] Waiting for 1 minute before next capture...")
            time.sleep(50)

        except KeyboardInterrupt:
            print_to_terminal("[INFO] Program stopped by user.")
            break
        except Exception as e:
            print_to_terminal(f"[ERROR] An unexpected error occurred: {e}")
            time.sleep(50)  # Memberi waktu untuk debugging

if __name__ == "__main__":
    main()