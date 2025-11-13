from pathlib import Path

from selene import browser, have


def test_demo():
    browser.open("/automation-practice-form")
    browser.element('#firstName').type('Mike')
    browser.element('#lastName').type('Schofield')
    browser.element('#userEmail').type('Mike_Schofield1311@test.com')
    browser.element('label[for="gender-radio-1"]').click()
    browser.element('#userNumber').type('9876543210')

    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click()
    browser.element('.react-datepicker__month-select option[value="1"]').click()
    browser.element('.react-datepicker__year-select').click()
    browser.element('.react-datepicker__year-select option[value="2002"]').click()
    browser.element('[aria-label="Choose Wednesday, February 20th, 2002"]').click()

    browser.element('#subjectsInput').type('Eng').press_enter()
    browser.element('label[for="hobbies-checkbox-1"]').click()

    picture_path = str(Path(__file__).parent.parent.joinpath('resources', "test.jpg").resolve())
    browser.element('#uploadPicture').set_value(picture_path)

    browser.element('#currentAddress').type('Москва, Вешняки 18')

    browser.element('#state').click()
    browser.all('[id^="react-select-3-option"]').element_by(have.text('NCR')).click()
    browser.element('#city').click()
    browser.all('[id^="react-select-4-option"]').element_by(have.text('Noida')).click()

    browser.element('#submit').click()


    browser.element('#example-modal-sizes-title-lg').should(have.text('Thanks for submitting the form'))

    browser.all('.modal-content table tbody tr td:nth-child(2)').should(have.exact_texts(
    'Mike Schofield',
    'Mike_Schofield1311@test.com',
    'Male',
    '9876543210',
    '20 February,2002',
    'English',
    'Sports',
    'test.jpg',
    'Москва, Вешняки 18',
    'NCR Noida'
    )
    )