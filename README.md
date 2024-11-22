# 🦠 VIRUS SPREAD SIMULATION 🦠
<br/>

## 📝 DESCRIPTION 📝

For the second coding week, our group has chosen to modelize a virus spread. This simulation asks the user for inputs such as:
- The **mortality** rate of the virus, as a percentage,
- The **contamination** rate of the virus, also as a percentage,
- The **length** of the sickness, in days.

Once the user has entered the data, our program will modelize a pandemic that follows it.

## 👥 GROUP MEMBERS 👥

Our team, **SALES**, is composed of:
- **S**olal BOUTIN KOSOWSKI
- **A**rthur FELD
- **L**ucile MEHU
- **E**lise DECKER
- **S**imon FIEHL

## 💡 HOW TO LAUNCH THE SIMULATION 💡

Here is how you can access our project!

### 🎯 GOING TO OUR MVP 🎯

Our **minimum viable product** was to represent the simulation in the user's terminal using:
- 'o' for a **healthy** person,
- 'x' for a **sick** one,
- '~' for a **recovered** person,  
- '$~~$' for a **dead** one.   

The population sample was of **2500** people, and the three inputs were the **mortality** rate, the **contamination** rate and the **duration** of the sickness. Here is how you can access it:

👉 **Check** you have both python and git installed and configured. 

👉 **Open** a new terminal on your computer.    

👉 **Clone** our main branch with SSH using the following command:   
`git clone git@gitlab-student.centralesupelec.fr:lucile.mehu/virus_spreading_simulation.git`   

👉 **Go** to the project directory: `cd Virus_spreading_simulation\` 

👉 **Go** to the MVP branch: `git checkout mvp`

👉 **Run** the MVP using the command: `python3 virus_simulation.py` if you have a MAC and `python virus_simulation.py` if not. 

👉 **Enter** the desired input and watch the simulation!

### 🚀 BEYOND THE MVP 🚀

Once we were finished with the MVP, we decided to go further and add an interface using `tkinter` and `matplotlib` , so make sure you have them installed.   

We created a **color theme 🎨**:
- <img src="greendot.jpeg" alt="drawing" width="20"/> : **healthy** people
- <img src="reddot.jpeg" alt="drawing" width="20"/> : **sick** people 
- <img src="bluedot.png" alt="drawing" width="20"/> : **recovered** people
- $~~~~~$ : **dead** people

and an **emoji theme 🙂**:
- `👤` : **healthy** people
- `🦠` : **sick** people 
- `😊` : **recovered** people
- `💀` : **dead** people

We later added a display showing the pandemic's **statistics** on the population sample, with **graphs** for exemple. Here is how you can access it:   

👉 **Open** a new terminal on your computer.    

👉 **Clone** our main branch with SSH using the following command:   
`git clone git@gitlab-student.centralesupelec.fr:lucile.mehu/virus_spreading_simulation.git`   

👉 **Go** to the project directory: `cd Virus_spreading_simulation\` 

👉 **Go** to the main branch: `git checkout main`

👉 **Run** beyond the MVP using the command: `python3 virus_spread_colors.py` if you have a MAC and `python virus_spread_colors.py` if not. If you want the simulation to run with emojis, run `virus_spread_emoji.py` instead of `virus_spread_colors.py`

👉 **Restart** the simulation by using command q on MAC and control q on others. 

👉 **Enter** the desired input and watch the simulation!

## 💯 TEST COVERAGE 💯

For the MVP, we tested the functions using pytest and our test covergage was of 78%.

Beyond the MVP, we created an interface and other functions that we couldn't test. The test coverage then became 48%.

<img src="thumbnail_image001.png" alt="testcoverage" width="2000"/>

