import os
import shutil

# مسار الفولدر الأساسي
base_folder = r"C:\Users\Mo3ti\Downloads\SHAREit\CPH2121"  # ← غيره للمسار بتاعك

for root, dirs, files in os.walk(base_folder, topdown=False):
    if root == base_folder:
        continue  # متشتغلش على الفولدر الأساسي نفسه
    for file in files:
        src_path = os.path.join(root, file)
        dst_path = os.path.join(base_folder, file)

        # لو فيه ملف بنفس الاسم، غير اسمه عشان ما يتكتبش فوقه
        if os.path.exists(dst_path):
            name, ext = os.path.splitext(file)
            i = 1
            while os.path.exists(dst_path):
                dst_path = os.path.join(base_folder, f"{name}_{i}{ext}")
                i += 1

        shutil.move(src_path, dst_path)

# امسح الفولدرات الفاضية بعد النقل
for root, dirs, _ in os.walk(base_folder, topdown=False):
    for d in dirs:
        folder_path = os.path.join(root, d)
        if not os.listdir(folder_path):
            os.rmdir(folder_path)

print("تم نقل كل الملفات للفولدر الأساسي وحذف الفولدرات الفاضية.")
