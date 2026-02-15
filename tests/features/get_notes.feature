Feature: Get all notes

  Scenario: Get notes when empty
    Given no notes exist
    When I send GET /notes
    Then status code is 200
    And response is empty list

  Scenario: Get notes when not empty
    Given notes exist
    When I send GET /notes
    Then status code is 200
    And response is not empty