Feature: Update note

  Scenario: Update note with valid id
    Given a note exists
    And I have update data
    When I send PUT /notes/{id}
    Then status code is 200
    And response has updated data

  Scenario: Update note with invalid id
    Given note id "999" does not exist
    And I have valid note data
    When I send PUT /notes/{id}
    Then status code is 404