import json

def bodyParser(body:bytes, content_type:str):
    filetype, filesubtype = content_type.split("/", 1)
    type_categories = {"image", "application", "text", "video", "audio"}
    
    if filetype in type_categories:
        if filetype=="application":
            if filesubtype=="json":
                data = json.loads(body.decode())
                with open("received_json.json", "w") as f:
                    json.dump(data, f, indent=4)
            elif filesubtype=="pdf":
                with open("received_pdf.pdf", "wb") as f:
                    f.write(body)
            else:
                raise TypeError("Unsupported application-subtype for parsing")
        elif filetype=="text":
            if filesubtype=="plain":
                with open("received_txt.txt", "wb") as f:
                    f.write(body)
            elif filesubtype=="html":
                with open("received_html.html", "wb") as f:
                    f.write(body)
            else:
                raise TypeError("Unsupported text-subtype for parsing")
        elif filetype=="image":
            if filesubtype=="png":
                with open("received_image.png", "wb") as f:
                    f.write(body)
            elif filesubtype=="jpg":
                with open("received_image.jpg", "wb") as f:
                    f.write(body)
            elif filesubtype=="gif":
                with open("received_image.gif", "wb") as f:
                    f.write(body)
            else:
                raise TypeError("Unsupported image-subtype for parsing")
        elif filetype=="video":
            if filesubtype=="mp4":
                with open("received_video.mp4", "wb") as f:
                    f.write(body)
            else:
                raise TypeError("Unsupported video-subtype for parsing")
        elif filetype=="audio":
            if filesubtype=="mpeg":
                with open("received_audio.mpeg", "wb") as f:
                    f.write(body)
            elif filesubtype=="mp3":
                with open("received_audio.mp3", "wb") as f:
                    f.write(body)
            else:
                raise TypeError("Unsupported audio-subtype for parsing")
    else:
        print("Cant Parse the given types(Not Implemented Yet)")