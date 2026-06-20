import pygame
import sys
import os
import sqlite3

# -------- RESOURCE PATH --------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# -------- DATABASE --------
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT,
    level INTEGER,
    score INTEGER
)
""")
conn.commit()

# -------- IMPORT LEVELS --------
from levels.level1 import run_level1
from levels.level2 import run_level2
from levels.level3 import run_level3
from levels.level4 import run_level4
from levels.level5 import run_level5

# -------- INIT --------
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CyberGuardians")

# -------- MUSIC --------
try:
    pygame.mixer.music.load(resource_path("assets/music/bg.mp3"))
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)
except:
    print("Music not found")

# -------- COLORS --------
WHITE=(255,255,255)
BLUE=(20,30,60)
GREEN=(0,200,0)
GRAY=(150,150,150)
RED=(255,0,0)

# -------- FONTS --------
font = pygame.font.SysFont(None,40)
title_font = pygame.font.SysFont(None,70)

# -------- LOGIN SCREEN (FIXED 🔥) --------
def login_screen():
    username = ""
    password = ""
    active = "user"
    error_msg = ""

    while True:
        screen.fill(BLUE)

        title = title_font.render("Login",True,WHITE)
        user_txt = font.render("Username: "+username,True,WHITE)
        pass_txt = font.render("Password: "+("*"*len(password)),True,WHITE)
        info = font.render("TAB to switch | ENTER to continue",True,GRAY)
        error = font.render(error_msg,True,RED)

        screen.blit(title,(300,100))
        screen.blit(user_txt,(200,250))
        screen.blit(pass_txt,(200,300))
        screen.blit(info,(180,400))
        screen.blit(error,(200,350))

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type==pygame.KEYDOWN:

                if event.key==pygame.K_TAB:
                    active = "pass" if active=="user" else "user"

                elif event.key==pygame.K_RETURN:

                    # 🔥 VALIDATION
                    if username.strip()=="" or password.strip()=="":
                        error_msg = "Please enter username & password!"
                    else:
                        return authenticate(username,password)

                elif event.key==pygame.K_BACKSPACE:
                    if active=="user":
                        username=username[:-1]
                    else:
                        password=password[:-1]

                else:
                    if active=="user":
                        username+=event.unicode
                    else:
                        password+=event.unicode

        pygame.display.update()

# -------- AUTH --------
def authenticate(username,password):
    cursor.execute("SELECT * FROM users WHERE username=?",(username,))
    data = cursor.fetchone()

    if data:
        if data[1]==password:
            return username, data[2], data[3]
        else:
            return username,1,0
    else:
        cursor.execute("INSERT INTO users VALUES(?,?,?,?)",(username,password,1,0))
        conn.commit()
        return username,1,0

# -------- SAVE --------
def save_progress(username,level,score):
    cursor.execute("UPDATE users SET level=?, score=? WHERE username=?",
                   (level,score,username))
    conn.commit()

# -------- LEVEL SELECT --------
def level_select(unlocked):
    buttons = [pygame.Rect(300,150+i*70,200,50) for i in range(5)]

    while True:
        screen.fill(BLUE)

        title = title_font.render("Select Level",True,WHITE)
        screen.blit(title,(250,50))

        for i,btn in enumerate(buttons):
            if i+1 <= unlocked:
                pygame.draw.rect(screen,GREEN,btn)
                txt = font.render(f"Level {i+1}",True,WHITE)
            else:
                pygame.draw.rect(screen,GRAY,btn)
                txt = font.render("Locked",True,WHITE)

            screen.blit(txt,(btn.x+50,btn.y+10))

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type==pygame.MOUSEBUTTONDOWN:
                for i,btn in enumerate(buttons):
                    if btn.collidepoint(event.pos) and i+1<=unlocked:
                        return i+1

        pygame.display.update()

# -------- GAME OVER --------
def game_over(score):
    while True:
        screen.fill((0,0,0))

        title = title_font.render("MISSION COMPLETE",True,GREEN)
        sc = font.render(f"Score: {score}",True,WHITE)
        restart = font.render("Press R to Restart",True,WHITE)
        quit_txt = font.render("Press Q to Quit",True,WHITE)

        screen.blit(title,(120,150))
        screen.blit(sc,(300,250))
        screen.blit(restart,(250,320))
        screen.blit(quit_txt,(250,370))

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_r:
                    return "restart"
                if event.key==pygame.K_q:
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

# -------- MAIN --------
def main():

    username, unlocked_level, total_score = login_screen()

    while True:

        level = level_select(unlocked_level)

        if level == 1:
            total_score += run_level1(screen)
            unlocked_level = max(unlocked_level,2)

        elif level == 2:
            total_score += run_level2(screen)
            unlocked_level = max(unlocked_level,3)

        elif level == 3:
            total_score += run_level3(screen)
            unlocked_level = max(unlocked_level,4)

        elif level == 4:
            total_score += run_level4(screen)
            unlocked_level = max(unlocked_level,5)

        elif level == 5:
            total_score += run_level5(screen)
            save_progress(username,unlocked_level,total_score)

            result = game_over(total_score)

            if result=="restart":
                main()

        save_progress(username,unlocked_level,total_score)

# -------- RUN --------
main()