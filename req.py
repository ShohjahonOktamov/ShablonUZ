# import requests
# import mimetypes
#
# with open("./oranges.png", "rb") as content:
#     file_bytes: bytes = content.read()
#
# name = "templates/oranges.png"
# token = "vercel_blob_rw_RUffj4laddQaoHFL_FZ8yU3smynV4kRskkB4Viy8sMbMe3U"
# blob_url = "https://blob.vercel-storage.com/"
#
# headers = {
#     "access": "public",
#     "authorization": f'Bearer {token}',
#     "x-content-type": mimetypes.guess_type(url=name, strict=False)[0],
#     "x-content-length": str(len(file_bytes))
# }
#
# print(requests.put(url=blob_url + name, headers=headers, data=file_bytes).json())


import requests

print(requests.post("https://shablon-uz-mu.vercel.app/api/templates/create").text)