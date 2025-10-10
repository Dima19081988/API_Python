import json
import requests
from settings import ya_token

class YDAPI:
    base_url = "https://cloud-api.yandex.net"
    def __init__(self, token):
        self.headers = {"Authorization": f"OAuth {token}"}

    def create_folder(self, folder):
        params = {"path": folder}
        response = requests.put(f"{self.base_url}/v1/disk/resources?path={folder}", headers=self.headers, params=params)
        return response.status_code

    def upload_file(self, path_to_file, path_to_disk):
        params = {
            "url": path_to_file,
            "path": path_to_disk
        }
        response = requests.post(f"{self.base_url}/v1/disk/resources/upload?url={path_to_file}&path={path_to_disk}",
                                 headers=self.headers,
                                 params=params)
        return response.status_code

def get_picture_with_text(text):
    url = f"https://cataas.com/cat/says/{text}"
    response = requests.get(url)
    return response.content

def get_json(filename, size):
    file_info = {
        "filename": filename,
        "size": size
    }
    with open("files_info.json", "w", encoding="utf-8") as f:
        json.dump(file_info, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    text = input("Введите текст для картинки: ")
    folder_name = "%2FPYAPI-136"
    ya_worker = YDAPI(ya_token)

    create_folder_status = ya_worker.create_folder(folder_name)
    print(f"Статус создания папки: {create_folder_status}")

    cat_image = get_picture_with_text(text)

    local_filename = f"cats/{text}.jpeg"
    with open(local_filename, "wb") as f:
        f.write(cat_image)

    file_size = len(cat_image)

    get_json(local_filename, file_size)

    disk_path = f"{folder_name}/{text}.jpeg"
    URL_file = f"https://cataas.com/cat/says/{text}"

    upload = ya_worker.upload_file(URL_file, disk_path)

    print(f"Статус загрузки файла: {upload}")










# pip freeze > requirements.txt



