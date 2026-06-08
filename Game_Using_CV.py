import cv2
import numpy as np
import random
import mediapipe as mp

ball_rad=10
ball_pos=[random.randint(ball_rad,700-ball_rad),random.randint(-200,0)]
ball_vel=[0,random.uniform(18,30)]
score = 0
lives = 3

basket_x = 350
basket_y = 650
basket_w = 120
basket_h = 20

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

while True:
    ret, frame = cap.read()

    if ret:
        frame = cv2.flip(frame,1)

        rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        results = hands.process(rgb)

        if results.multi_hand_landmarks:

            for hand in results.multi_hand_landmarks:

                h,w,_ = frame.shape

                index_tip = hand.landmark[8]

                cx = int(index_tip.x*w)

                basket_x = int((cx/w)*700)

                mp_draw.draw_landmarks(
                    frame,
                    hand,
                    mp_hands.HAND_CONNECTIONS
                )
    ball_pos[1]+=ball_vel[1]
    if ball_pos[1] >= basket_y-ball_rad:
        if basket_x-basket_w//2 <= ball_pos[0] <= basket_x+basket_w//2:
            score += 1
        else:
            lives -= 1
        ball_pos=[
            random.randint(ball_rad,700-ball_rad),
            random.randint(-200,0)
        ]

        ball_vel=[0,random.uniform(18,35)]
    game_win=np.zeros((700,700,3),dtype=np.uint8)
    cv2.circle(game_win,(int(ball_pos[0]),int(ball_pos[1])),ball_rad,(70,200,255),-1)
    cv2.rectangle(
    game_win,
    (basket_x-basket_w//2,basket_y),
    (basket_x+basket_w//2,basket_y+basket_h),
    (0,255,0),
    -1
    )
    cv2.putText(
    game_win,
    f"Lives : {lives}",
    (20,80),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0,0,255),
    2

    )
    cv2.putText(
    game_win,
    f"Score : {score}",
    (20,40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255,255,255),
    2
)
    if lives <= 0:

        cv2.putText(
            game_win,
            "GAME OVER",
            (180,350),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            (0,0,255),
            4
        )

        cv2.imshow("Catch the ball",game_win)
        cv2.waitKey(3000)
        break

    cv2.imshow('Catch the ball',game_win)
    cv2.imshow("Hand Tracking",frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()