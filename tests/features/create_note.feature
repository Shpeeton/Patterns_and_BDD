Feature: Create note

  Scenario: Create note with valid data
    Given I have valid note data
    When I send POST /notes
    Then status code is 200
    And response has id and correct data

  Scenario: Create note with invalid data
    Given I have invalid note data
    When I send POST /notes
    Then status code is 422