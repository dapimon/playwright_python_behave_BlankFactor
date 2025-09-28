# BlankFacktor technical test

this is a test automation code that runs a test using playwright and bhabe to have gherkin syntax 

## Instalation 
### Install Playwright
- pip install pytest-playwright
- playwright install

### Install python-behave
- pip install behave
- To know more you can go to [behave](https://www.tutorialspoint.com/behave/behave_command_line.htm)

## Run 
- To run all the scenarios, just use the command behave
- To run and create a json report use the command behave -f json.pretty -o my_reports.json 
- also you can run it using  pytest --headed 
- to check more for [pytest](https://playwright.dev/python/docs/running-tests)

## Code Gen

to run the code gen just ues the command playwright codegen 