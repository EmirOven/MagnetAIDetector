from ollama import Client
from tkinter import filedialog

print("""PY Started Python script!""")

PREFFERED_MODEL = "qwen3.5:9b"
ollamaClient = Client("")

existingModels = ollamaClient.list()
qwenExists = False

# Check if model exists
for model in existingModels.get("models", []):
  modelname = model.get("model")
  if modelname == PREFFERED_MODEL:
    qwenExists = True
    print(f"""PY The model {PREFFERED_MODEL} is already installed""")

# If model does not exist, prompt the user to get the model
if not qwenExists:
  print(f"""PY The model {PREFFERED_MODEL} is not installed""")
  print(
      "PY The model needs to be installed. This will take about 6-7GB of space. Depending on your internet speed, this might take a while."
  )
  answer = ""

  while True:
    answer = input("PY Install the model now? (yes/no)")
    answerNormalized = answer.lower()

    if answerNormalized == "yes" or answerNormalized == "no":
      answer = answerNormalized
      break

  if answerNormalized == "yes":
    print("PY Getting the AI model...")
    for pullResponse in ollamaClient.pull(PREFFERED_MODEL, stream=True):
      # Depending on the task, you can access completion percentage, status, or digest
      status = pullResponse.get('status')
      completed = pullResponse.get('completed', 0)
      total = pullResponse.get('total', 1)

      # Calculate simple percentage
      if (completed != None and total != None):
        percent = (completed / total) * 100 if total else 0
        print(f"PY {status}: {percent:.2f}%", end='\r')

    print("/n")
  else:
    print("PY The model is not installed. Exiting now...")
    exit(0)

# Ask the user for images
print("PY Please select images to be analysed. The images must be from the same magnet.")

selected_images = filedialog.askopenfiles(mode="r",
                                          filetypes=[
                                              ("Image Files",
                                               ["*.png", "*.jpg", "*.jpeg"])
                                          ])

imports_more = input("PY Want to import more images? (y/n)")

while imports_more.lower() != "n":
  if imports_more.lower() == "y":
    selected_images += filedialog.askopenfiles(
        mode="r", filetypes=[("Image Files", ["*.png", "*.jpg", "*.jpeg"])])

  imports_more = input("PY Want to import more images? (y/n)")

selected_images_paths: list[str] = []

for file in selected_images:
  selected_images_paths.append(file.name)

from prompt import prompt
from pydantic import BaseModel


# Structured output struct
class Result(BaseModel):
  score: int
  reason: str


print(
    "PY The model is now evaluating the images. Since the model is running locally, this might take some while (2-10 minutes). Please be patient..."
)
# Ask the AI
response = ollamaClient.chat(PREFFERED_MODEL,
                             messages=[{
                                 "role": "system",
                                 "content": prompt,
                                 "images": selected_images_paths
                             }],
                             options={"num_ctx": 16000},
                             format=Result.model_json_schema())

print("PY The model has created results")
print(
    f"PY The score is {Result.model_validate_json(response.message.content).score}"
)

print(
    f"PY The reasoning is: {Result.model_validate_json(response.message.content).reason}"
)
