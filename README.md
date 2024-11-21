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

Once we were finished with the MVP, we decided to go further and add an interface using `tkinter`.   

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

👉 **Run** the MVP using the command: `python3 Virus_spread.py` if you have a MAC and `python Virus_spread.py` if not. 

👉 **Enter** the desired input and watch the simulation!

## 💯 TEST COVERAGE 💯

<img src="https://attachments.office.net/owa/elise.decker%40student-cs.fr/service.svc/s/GetAttachmentThumbnail?id=AAMkAGRjMmQwYTBlLTVjYzMtNDllMy1hYTdhLTcyNGQ1OGVmMzcxZABGAAAAAABx%2BN9T2JdPRq3%2BXQFdc8OWBwCMjIgDmIEsRLoLqxjhTDc2AAAAAAEMAACMjIgDmIEsRLoLqxjhTDc2AABxd3f8AAABEgAQAO%2FNEpjdREZMu4nsO4eTNgg%3D&thumbnailType=2&token=eyJhbGciOiJSUzI1NiIsImtpZCI6IkEzMDVCMkU1Q0ZERjFGQTFBODgyNTU2MzM3NDhCQkNBRTAxNUU5OTIiLCJ0eXAiOiJKV1QiLCJ4NXQiOiJvd1d5NWNfZkg2R29nbFZqTjBpN3l1QVY2WkkifQ.eyJvcmlnaW4iOiJodHRwczovL291dGxvb2sub2ZmaWNlLmNvbSIsInVjIjoiNTdiMzc2ZDdmNDM0NDhkZGIxMDg0OWNmMGYyNDI0NTMiLCJzaWduaW5fc3RhdGUiOiJrbXNpIiwidmVyIjoiRXhjaGFuZ2UuQ2FsbGJhY2suVjEiLCJhcHBjdHhzZW5kZXIiOiJPd2FEb3dubG9hZEA2MWYzZTNiOC05YjUyLTQzM2EtYTRlYi1jNjczMzRjZTU0ZDUiLCJpc3NyaW5nIjoiV1ciLCJhcHBjdHgiOiJ7XCJtc2V4Y2hwcm90XCI6XCJvd2FcIixcInB1aWRcIjpcIjExNTM4MDExMjkxMTAwNjE4MzVcIixcInNjb3BlXCI6XCJPd2FEb3dubG9hZFwiLFwib2lkXCI6XCI1ZjMyMWYxOS1jYzQyLTRjNDktYjc5NC1kZWI3NTkzNDU2MDJcIixcInByaW1hcnlzaWRcIjpcIlMtMS01LTIxLTI5Mzc5NzE2NzAtMjkxNDg1NTM2Ny0yODI5MjU3OTAwLTQ5MDY2MjE4XCJ9IiwibmJmIjoxNzMyMTk3MDYyLCJleHAiOjE3MzIxOTczNjIsImlzcyI6IjAwMDAwMDAyLTAwMDAtMGZmMS1jZTAwLTAwMDAwMDAwMDAwMEA2MWYzZTNiOC05YjUyLTQzM2EtYTRlYi1jNjczMzRjZTU0ZDUiLCJhdWQiOiIwMDAwMDAwMi0wMDAwLTBmZjEtY2UwMC0wMDAwMDAwMDAwMDAvYXR0YWNobWVudHMub2ZmaWNlLm5ldEA2MWYzZTNiOC05YjUyLTQzM2EtYTRlYi1jNjczMzRjZTU0ZDUiLCJoYXBwIjoib3dhIn0.hnxL2To5TNbO6ziCKlqmHAe7JLCXyq0LBtT1wjA514JSQp9XF8yRpkymVY5z_H4JdEmOeJloJgtIPEp2TEN2pRYAkh_Qn8ivZRweggM662MduSyjipZV4IFIGyr4MaTgjx81sz4t5sL8ozHmsokLAX4Uz2u6BysUZ6kgD97vqgys-YOR7qakCxjIvUxVV6Wp0VdxzEQgfssApF60b8REiBmRUnHNa3ym3DEwtDoSCEyD5aacsq9djRO8lCYxnM5ptA5pk24HLeZYp5irHNp6x5b-mUHO13u8vW4h_iQF41SxwDw5_ahs8YqadML7iYLuOsRpFlh6no6qsM9jpwOo4w&X-OWA-CANARY=wTQ4TXDYexMAAAAAAAAAAMD394wzCt0YfJBqTDT9SpJx-4uc8SKmthQ_4QvzCDIDrbF7ijjvL4A.&owa=outlook.office.com&scriptVer=20241108003.29&clientId=544E807FB6474A7CBA211A38BB75D145&animation=true" alt="drawing" width="2000"/>

