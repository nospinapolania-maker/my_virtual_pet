<h1 align="center">My Virtual Pet</h1>

<p align="center">
  A beginner-friendly Python terminal game about taking care of a virtual pet.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.x-blue">
  <img alt="Project Type" src="https://img.shields.io/badge/Project-Terminal%20Game-green">
  <img alt="Made for Code in Place" src="https://img.shields.io/badge/Made%20for-Code%20in%20Place-orange">
</p>

---

## Overview

**My Virtual Pet** is a simple Python game where players care for a virtual pet for 10 days.

Each pet starts with random stats, so every game feels a little different. Players make choices that affect the pet's hunger, energy, happiness, cleanliness, health, and coins.

The goal is to keep the pet healthy until day 10. If the pet's health gets too low, the game ends. If the pet reaches day 10, the player wins.

---

## Game Preview

```text
====================================
           MY VIRTUAL PET
====================================

---------- STATUS ----------
 /\_/\
( (._.) )
 > ^ <
Name: Pixel
Day: 1
Mood: calm
Hunger:      [####------] 4/10
Energy:      [########--] 8/10
Happiness:   [######----] 6/10
Cleanliness: [#######---] 7/10
Health:      [#########-] 9/10
Coins: 4
----------------------------
```

---

## Features

| Feature | Description |
| --- | --- |
| Random starting stats | Each new pet begins with different values. |
| Interactive menu | Players choose what to do each day. |
| Pet mood system | The pet's mood changes based on its stats. |
| ASCII pet drawing | The pet has a small terminal drawing. |
| Coin system | Coins are used for food and vet visits. |
| Random events | Surprise events can happen after actions. |
| Win and game-over conditions | The player wins by keeping the pet healthy for 10 days. |

---

## How To Run

Make sure Python is installed on your computer.

Run the project from the terminal:

```bash
python virtual_pet.py
```

On some Windows computers, you may need to use:

```bash
py virtual_pet.py
```

---

## How To Play

When the game starts, choose a name for your pet. Then use the menu to decide what to do each day.

| Option | Action |
| --- | --- |
| 1 | Feed |
| 2 | Play |
| 3 | Sleep |
| 4 | Bathe |
| 5 | Visit the vet |
| 6 | Check status |
| 7 | Exit |

Each choice changes the pet's stats. Some actions cost coins, while other actions can help the pet earn coins. After most actions, a new day begins and a random event may happen.

---

## Python Concepts Used

This project demonstrates:

| Concept | How it is used |
| --- | --- |
| Variables | Store values like stats, coins, and menu choices. |
| Dictionaries | Store all pet information in one place. |
| Functions | Organize actions like feeding, playing, and sleeping. |
| Conditionals | Decide what happens based on the player's choice. |
| Loops | Keep the game running until the player wins, loses, or exits. |
| User input | Let the player interact with the game. |
| Random numbers | Create random stats and surprise events. |
| F-strings | Format messages shown in the terminal. |

---

## Project Structure

```text
my-virtual-pet/
|-- .gitignore
|-- README.md
`-- virtual_pet.py
```

---

## Future Improvements

- Add different pet types.
- Add more ASCII drawings.
- Save and load a game.
- Add more random events.
- Create a graphical version with a user interface.

---

## About

This project was created as a **Code in Place final project**. It is designed to be easy to read, beginner-friendly, and fun to play from the terminal.
