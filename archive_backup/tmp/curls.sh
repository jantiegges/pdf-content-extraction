curl https://api.openai.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "deepseek-chat",
    "messages": [
      {"role": "user", "content": "Hello, how are you?"}
    ]
  }'

curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer YOUR_API_KEY"

/p/scratch/westai0039/dny/pdf-content_extraction/e2e_extraction/models/deepseek_r1

curl -X POST "http://10.11.185.145:8000/v1/completions" \
     -H "Content-Type: application/json" \
     -d '{
           "model": "/p/scratch/westai0039/dny/pdf-content_extraction/e2e_extraction/models/deepseek_r1",
           "prompt": "Hello, world!",
           "max_tokens": 100
         }'
