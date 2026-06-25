import os
import zipfile
import shutil

def main():
    zip_filename = 'DataFiles.zip'
    source_dir = 'DataFiles'

    if os.path.exists(zip_filename):
        print(f"開始解壓縮 {zip_filename}...")
        with zipfile.ZipFile(zip_filename, 'r') as zip_ref:
            zip_ref.extractall('.')
        print("解壓縮完成！\n" + "-"*30)
    else:
        print(f"錯誤：找不到 {zip_filename}，請確認已下載並放置於同一目錄下。")
        return

    if not os.path.exists(source_dir):
        print(f"錯誤：找不到 {source_dir} 目錄。")
        return

    print("開始進行檔案分類...")
    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)
        
        if os.path.isfile(file_path):
            name, ext = os.path.splitext(filename)
            
            ext_name = ext[1:].lower() 
            
            
            if ext_name:
                target_dir = os.path.join(source_dir, ext_name)
                
                if not os.path.exists(target_dir):
                    os.makedirs(target_dir)
                    print(f"-> 建立新目錄：{target_dir}")
                
                target_file_path = os.path.join(target_dir, filename)
                shutil.move(file_path, target_file_path)
                print(f"已移動：{filename}  =>  {ext_name}/ 目錄下")

    print("-" * 30)
    print("所有檔案分類處理完畢！")

if __name__ == '__main__':
    main()