import requests
from config  import HF_API_KEY

model_id="nlpconnect/vit-gpt2-image-captioning"
api_url="https://router.huggingface.co/hf-inference/models/{model_id}"

headers={
    "Authorization":f"Bearer {HF_API_KEY}"
}

def caption_single_image():
    image_source="cricket3.png"
    try:
        with open (image_source, "rb")as f:
            image_bytes=f.read
    except Exception as e:
        print("ould not load image")
        return
    
    response=requests.post(api_url,headers=headers, data=image_bytes)
    result=response.json()

    if isinstance(result,dict) and "error" in result:
        print(f"[Error]{result["error"]}")
        return
    
    caption=result[0].get("generated_text","No caption found")
    print("image:",image_source)
    print("caption:", caption)

def main():
    caption_single_image()

if __name__=="__main__":
    main()
    

