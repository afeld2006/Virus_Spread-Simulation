# 🦠 VIRUS SPREAD SIMULATION 🦠
<br/>

## 📖 OVERVIEW 📖

For the second coding week, our group has chosen to modelize a virus spread. Our aim is for the user to input some factors, like spread rate and mortality rate, to receive a visual representation of the resulting pandemic. 

## 👥 GROUP MEMBERS 👥

Our team, **SALES**, is composed of:
- **S**olal BOUTIN KOSOWSKI
- **A**rthur FELD
- **L**ucile MEHU
- **E**lise DECKER
- **S**imon FIEHL


## 📝 DESCRIPTION 📝

This simulation asks the user for inputs such as:
- The **mortality** rate of the virus, as a percentage,
- The **contamination** rate of the virus, also as a percentage,
- The **length** of the sickness, in days.

Once the user has entered the data, our program will modelize a pandemic that follows it. Different modes can be chosen to visualize the pandemic, like the **colors** mode or the **emoji** mode.

##### 1. Colors mode 🎨
- <img src="greendot.jpeg" alt="drawing" width="20"/> : **healthy** people
- <img src="reddot.jpeg" alt="drawing" width="20"/> : **sick** people 
- <img src="bluedot.png" alt="drawing" width="20"/> : **recovered** people
- $~~~~~$ : **dead** people

##### 2. Emoji mode 🙂
- `👤` : **healthy** people
- `🦠` : **sick** people 
- `😊` : **recovered** people
- `💀` : **dead** people

## 💡 HOW TO LAUNCH THE SIMULATION 💡

Here is how you can access our project!

### 🎯 GOING TO OUR MVP 🎯

Our **minimum viable product** was to represent the simulation in the user's terminal using an 'o' for a **healthy** person, an 'x' for a **sick** one, a '~' for a **recovered** person, and an empty space for a **dead** one. The population sample was of **2500** people, and the three inputs were the **mortality** rate, the **contamination** rate and the **length** of the sickness. Here is how you can access it:

👉 **Check** you have both python and git installed and configured. 

👉 **Open** a new terminal on your computer.    

👉 **Clone** our main branch with SSH using the following command:   
`git clone git@gitlab-student.centralesupelec.fr:lucile.mehu/virus_spreading_simulation.git`   

👉 **Go** to the project directory: `cd Virus_spreading_simulation\` 

👉 **Go** to the MVP branch: `git checkout mvp`

👉 **Run** the MVP using the command: `python3 virus_simulation.py` if you have a MAC and `python virus_simulation.py` if not. 

👉 **Enter** the desired input and watch the simulation!

### 🚀 BEYOND THE MVP 🚀

Once we were finished with the MVP, we decided to go further and add an interface using `tkinter`. We created the **color theme** and the **emoji theme**, as well as a display showing the pandemic's **statistics** on the population sample, with **graphs** for exemple. Here is how you can access it:   

👉 **Open** a new terminal on your computer.    

👉 **Clone** our main branch with SSH using the following command:   
`git clone git@gitlab-student.centralesupelec.fr:lucile.mehu/virus_spreading_simulation.git`   

👉 **Go** to the project directory: `cd Virus_spreading_simulation\` 

👉 **Go** to the main branch: `git checkout main`

👉 **Run** the MVP using the command: `python3 Virus_spread.py` if you have a MAC and `python Virus_spread.py` if not. 

👉 **Enter** the desired input and watch the simulation!

## 💯 TEST COVERAGE 💯


