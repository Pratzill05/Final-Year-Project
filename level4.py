import pygame

def run_level4(screen):

    pygame.mixer.init()

    correct = pygame.mixer.Sound("assets/sounds/correct.wav")
    wrong = pygame.mixer.Sound("assets/sounds/wrong.wav")

    font = pygame.font.SysFont(None,35)

    questions = [
        {
            "text":"Caller says he is bank officer asking OTP",
            "correct":"scam",
            "tip":"Banks never ask OTP on call"
        },
        {
            "text":"Friend asking money urgently on WhatsApp",
            "correct":"verify",
            "tip":"Always verify before sending money"
        }
    ]

    score = 0

    for q in questions:

        answered = False
        message = ""
        start = pygame.time.get_ticks()

        while not answered:

            time_left = 10 - (pygame.time.get_ticks()-start)//1000

            if time_left <= 0:
                message = "Time Up!"
                start = pygame.time.get_ticks()

            screen.fill((20,30,60))

            btn1 = pygame.Rect(150,400,200,60)
            btn2 = pygame.Rect(450,400,200,60)

            pygame.draw.rect(screen,(200,0,0),btn1)
            pygame.draw.rect(screen,(0,200,0),btn2)

            screen.blit(font.render(q["text"],True,(255,255,255)),(80,200))
            screen.blit(font.render(message,True,(255,255,0)),(200,500))

            screen.blit(font.render("Scam",True,(255,255,255)),(220,420))
            screen.blit(font.render("Verify",True,(255,255,255)),(480,420))

            for event in pygame.event.get():

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if btn1.collidepoint(event.pos):
                        if q["correct"]=="scam":
                            correct.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong.play()
                            message="Wrong! "+q["tip"]

                    if btn2.collidepoint(event.pos):
                        if q["correct"]=="verify":
                            correct.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong.play()
                            message="Wrong! "+q["tip"]

            pygame.display.update()

    return score