import cv2
import random
import keras
import numpy

camera = cv2.VideoCapture(0)

while True:

    _, image = camera.read()

    image = image[0:300, 0:300]
    cv2.imshow("print", image)

    
    if cv2.waitKey(1) & 0xFF == ord('c'):
        image_to_process = image

        break

#preprocessing treatment
image_to_process = cv2.cvtColor(image_to_process, cv2.COLOR_BGR2GRAY)
image_to_process =  cv2.resize(image_to_process, (124, 124), interpolation=cv2.INTER_LINEAR)
image_to_process = image_to_process.reshape(1, 124, 124, 1)


#choose random choice
bot_choice_move = random.choice(["rock", "paper", "scissors"])

#analisye the image
loaded_model = keras.saving.load_model("rps_ai.keras")

prediction = loaded_model.predict(image_to_process)[0]


human_choice_dict = {0:"rock", 1:"paper", 2:"scissors"}

human_choice = human_choice_dict[numpy.argmax(prediction)]

human_win_pairs = [("rock", "paper"), ("paper", "scissors"), ("scissors", "rock")]

bot_win_pairs = [("paper", "rock"), ("rock", "scissors"), ("scissors", "paper")]

print("bot choice: ", bot_choice_move)
print("your choice: ", human_choice)

if bot_choice_move == human_choice:
    print("it is a tie!")
elif (bot_choice_move, human_choice) in human_win_pairs:
    print("huamn wins!")

elif (bot_choice_move, human_choice) in bot_win_pairs:
    print("huamn wins!")