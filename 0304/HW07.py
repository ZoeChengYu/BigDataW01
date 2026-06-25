import os
import zipfile

def print_tree(dir_path, depth=0, is_last_list=None):
    if is_last_list is None:
        is_last_list = []
    base_name = os.path.basename(os.path.normpath(dir_path))

    if depth == 0:
        print(f" {base_name}")
    else:
        prefix = " "
        for is_last in is_last_list[:-1]:
            if is_last:
                prefix += "   " 
            else:
                prefix += "|  " 
        
        prefix += "|__" + base_name
        print(prefix)

    if os.path.isdir(dir_path):
        try:
            children = sorted(os.listdir(dir_path))
        except PermissionError:
            children = []
        
        for i, child in enumerate(children):
            child_path = os.path.join(dir_path, child)
            is_last_child = (i == len(children) - 1)
            print_tree(child_path, depth + 1, is_last_list + [is_last_child])


def main():
    zip_filename = 'DirDemo.zip'
    target_dir = 'DirDemo'

    if os.path.exists(zip_filename) and not os.path.exists(target_dir):
        print(f"正在解壓縮 {zip_filename}...")
        with zipfile.ZipFile(zip_filename, 'r') as zip_ref:
            zip_ref.extractall('.')
        print("解壓縮完成！\n" + "="*30)

    if os.path.exists(target_dir):
        print_tree(target_dir)
    else:
        print(f"錯誤：找不到 '{target_dir}' 目錄。請確認您的檔案已經下載並放在與此腳本同一個資料夾。")

if __name__ == '__main__':
    main()