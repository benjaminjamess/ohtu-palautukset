*** Settings ***
Resource  resource.robot
Suite Setup  Start Application And Configure Browser
Suite Teardown  Close Browser And Stop Application
Test Setup  Go To Starting Page

*** Test Cases ***
Starting Page Offers Three Game Modes
    Get Title  ==  Kivi, paperi, sakset
    Get Text  body  *=  Valitse pelimuoto
    Get Text  body  *=  Ihmistä vastaan
    Get Text  body  *=  Tekoälyä vastaan
    Get Text  body  *=  Parannettua tekoälyä vastaan

Player Versus Player Round Is Recorded
    Click  button >> text=Ihmistä vastaan
    Get Text  body  *=  Pelaaja vs. pelaaja
    Click  css=input[name="first_move"][value="k"]
    Click  css=input[name="second_move"][value="k"]
    Click  button >> text=Pelaa kierros
    Get Text  body  *=  Tasapelit
    Get Text  body  *=  Edellinen kierros: K – K

AI Game Records A Move
    Click  button[name="mode"][value="b"]
    Get Text  body  *=  Pelaaja vs. tekoäly
    Click  button >> text=Kivi
    Get Text  body  *=  Edellinen kierros: K –

Improved AI Game Can Be Reset
    Click  button[name="mode"][value="c"]
    Get Text  body  *=  Pelaaja vs. parannettu tekoäly
    Click  button >> text=Aloita uusi peli
    Get Text  body  *=  Valitse pelimuoto

Player Wins At Three With A Two-Win Lead
    Start Player Versus Player
    Play Player Round  k  s
    Play Player Round  k  p
    Play Player Round  k  s
    Play Player Round  k  s
    Get Text  body  *=  Ensimmäinen pelaaja voitti pelin!
    ${play_button_count}=  Get Element Count  button >> text=Pelaa kierros
    Should Be Equal As Integers  ${play_button_count}  0

Player Continues At Three Wins Without A Two-Win Lead
    Start Player Versus Player
    Play Player Round  k  s
    Play Player Round  k  p
    Play Player Round  k  s
    Play Player Round  k  p
    Play Player Round  k  s
    ${play_button_count}=  Get Element Count  button >> text=Pelaa kierros
    Should Be Equal As Integers  ${play_button_count}  1
    Play Player Round  k  s
    Get Text  body  *=  Ensimmäinen pelaaja voitti pelin!

*** Keywords ***
Start Player Versus Player
    Click  button[name="mode"][value="a"]

Play Player Round
    [Arguments]  ${first_move}  ${second_move}
    Click  css=input[name="first_move"][value="${first_move}"]
    Click  css=input[name="second_move"][value="${second_move}"]
    Click  button >> text=Pelaa kierros
