Feature: Get note by id

  Scenario: Get note with valid id
    Given a note exists
    When I send GET /notes/{id}
    Then status code is 200
    And response has correct note data

  Scenario: Get note with invalid id
    Given note id "999" does not exist
    When I send GET /notes/{id}
    Then status code is 404