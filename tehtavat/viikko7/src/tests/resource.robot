*** Settings ***
Library  Browser
Library  Process

*** Variables ***
${SERVER}        localhost:5001
${HOME_URL}      http://${SERVER}/
${BROWSER}       chromium
${HEADLESS}      false

*** Keywords ***
Start Application And Configure Browser
    Start Process  uv  run  python  src/index.py  alias=webapp
    Open And Configure Browser
    Wait Until Keyword Succeeds  30 sec  1 sec  Go To  ${HOME_URL}

Close Browser And Stop Application
    Close Browser
    Terminate Process  webapp

Open And Configure Browser
    IF  $HEADLESS == 'true'
        New Browser  browser=${BROWSER}  headless=True
    ELSE
        New Browser  browser=${BROWSER}  headless=False
    END
    New Context
    New Page  about:blank

Go To Starting Page
    Go To  ${HOME_URL}
    ${reset_count}=  Get Element Count  css=button.secondary
    IF  $reset_count > 0
        Click  css=button.secondary
    END
