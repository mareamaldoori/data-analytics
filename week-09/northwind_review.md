# Northwind Database Review

### Categories
- Row count: 8
- Each record represents a product category.
- Primary key: CategoryID
- Parent tables: None

### CategoryID
- Represents a unique category identifier.
- Example values: 1, 2, 3.
- Primary key: Yes.
- Foreign key: No.
- Useful in Power BI: Yes, for connecting tables.
- Appropriately named: Yes.
- Data type: Whole number.
- Calculations: Distinct count of categories.

### CategoryName
- Represents the name of a product category.
- Example values: Beverages, Condiments.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: Yes, for grouping products.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Sales by category.

### Description
- Represents a description of each category.
- Example: Cheeses.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, not needed for sales analysis.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: None.

### Picture
- Represents an image of the category.
- Example value: NULL.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, not needed for analysis.
- Appropriately named: Yes.
- Data type: Binary (source data).
- Calculations: None.

## Customers

- Row count: 93
- Each record represents a customer.
- Primary key: CustomerID
- Parent tables: None

### CustomerID

- Represents a unique customer identifier.
- Example values: ALFKI, ANATR.
- Primary key: Yes.
- Foreign key: No.
- Useful in Power BI: Yes, for connecting tables.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Distinct count of customers.

### CompanyName
- Represents the customer's company name.
- Example: Around the Horn.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: Yes, to identify customers.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Sales by company.

### ContactName
- Represents the customer's contact person.
- Example: Maria Anders.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, not needed for sales.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: None.

### ContactTitle
- Represents the contact person's job title.
- Example: Owner, Sales Representative.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, not needed for sales.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: None.

### Address
- Represents the customer's street address.
- Example: 120 Hanover Sq.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, city and country are enough.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: None.

### City
- Represents the customer's city.
- Example: Berlin, London.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: Yes, for geographic analysis.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Sales by city.

### Region
- Represents the customer's state or region.
- Example: BC, NULL.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: Yes, for regional analysis.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Sales by region.

### PostalCode
- Represents the customer's postal code.
- Example: 12209, WA1 1DP.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: Yes, for geographic analysis.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Sales by postal code.

### Country
- Represents the customer's country.
- Example: Germany, Mexico, UK.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: Yes, for geographic analysis.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: Sales by country.

### Phone
- Represents the customer's phone number.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, not needed for sales.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: None.

### Fax
- Represents the customer's fax number.
- Primary key: No.
- Foreign key: No.
- Useful in Power BI: No, not needed for sales.
- Appropriately named: Yes.
- Data type: Text.
- Calculations: None.

## Employees

- Row count: 9
- Each record represents an employee.
- Primary key: EmployeeID
- Parent table: Employees

### EmployeeID
- Meaning: Unique employee ID, like 1 or 2.
- PK: Yes.
- FK: No.
- Power BI: Connects tables.
- Name: Appropriate.
- Data type: Whole number.
- Calculations: Employee count.

### LastName
- Meaning: Employee last name.
- PK: No
- FK: No.
- Power BI: Yes.
- Name: Appropriate.
- Data type: Text.
- Calculations: Full name.

### FirstName
- Meaning: Employee's first name.
- PK: No.
- FK: No
- Power BI: Yes.
- Name: Appropriatw.
- Data type: Text.
- Calculations: Full name.

### Title
- Meaning: Employee job title, such as Sales Representative.
- PK: No.
- FK: No.
- Power BI: Yes, groups employees by role.
- Name: Rename to JobTitle.
- Data type: Text.
- Calculations: Sales by job title.

### TitleOfCourtesy
- Meaning: Courtesy title, such as Mr. or Ms.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### BirthDate
- Meaning: Employee date of birth.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales analysis.
- Name: Appropriate.
- Data type: Date.
- Calculations: Employee age.

### HireDate
- Meaning: Date the employee was hired.
- PK: No.
- FK: No.
- Power BI: Yes, measures employee experience.
- Name: Appropriate.
- Data type: Date.
- Calculations: Years of employment.

### Address
- Meaning: Employee street address.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### City
- Meaning: Employee city, such as Seattle.
- PK: No.
- FK: No.
- Power BI: Yes, geographic analysis.
- Name: Appropriate.
- Data type: Text.
- Calculations: Sales by employee city.

### Region
- Meaning: Employee state or region, such as WA.
- PK: No.
- FK: No.
- Power BI: Yes, geographic analysis.
- Name: Appropriate.
- Data type: Text.
- Calculations: Sales by employee region.

### PostalCode
- Meaning: Employee postal code.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### Country
- Meaning: Employee country, such as USA.
PK: No.
- FK: No.
- Power BI: Yes, geographic analysis.
- Name: Appropriate.
- Data type: Text.
- Calculations: Sales by employee country.

### HomePhone
- Meaning: Employee home phone number.
- PK: No.
- FK: No.
- Power BI: No, contact information.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### Extension
- Meaning: Employee phone extension.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### Photo
- Meaning: Employee photograph.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Binary (source data).
- Calculations: None.

### Notes
- Meaning: Additional employee information.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### ReportsTo
- Meaning: ID of the employee's manager.
- PK: No.
- FK: Yes, references EmployeeID.
- Power BI: Yes, identifies managers.
- Name: Rename to ManagerID.
- Data type: Whole number.
- Calculations: Employees per manager.

### PhotoPath
- Meaning: Location of the employee's photograph.
- PK: No.
- FK: No.
- Power BI: No, unnecessary for sales.
- Name: Appropriate.
- Data type: Text.
- Calculations: None.

### Salary
- Meaning: Employee compensation.
- PK: No.
- FK: No.
- Power BI: Yes, for compensation analysis.
- Name: Appropriate.
- Data type: Decimal number, currency format.
- Calculations: Average salary and total salary.
