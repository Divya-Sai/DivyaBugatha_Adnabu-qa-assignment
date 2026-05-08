QA Automation – AdNabu Store Test
Overview

This project automates a basic end-to-end user flow for an e-commerce website:

Open the store
Enter store password
Search for a product
Select product from results
Add product to cart
Validate cart drawer appears

Automation is built using:

Python
Selenium WebDriver
Pytest
WebDriver Manager
Project Setup
1. Prerequisites

Ensure the following are installed on your system:

Python 3.8 or above
Google Chrome browser
pip (Python package manager)

Check Python version:

python3 --version

2. Install Dependencies

Navigate to your project folder and run:

python3 -m pip install selenium pytest webdriver-manager

3. Project Structure
AdNabu_QA_Assignment/tests
│
├── test_search_and_add_to_cart.py
└── README.md

4. Test Case Covered
Scenario: Search Product and Add to Cart

Steps Automated:

Launch the Chrome browser
Open AdNabu test store
Enter store password (AdNabuQA)
Click the search icon
Search product: Selling Plans Ski Wax
Select a product from the results
Click “Add to cart.”
Validate the cart drawer appears

5. How to Run Tests
Run all tests using Pytest
python3 -m pytest -s tests/testSearchAndAddToCart.py

6. Expected Output

If the test passes successfully:

Product added to cart successfully
1 passed

Output:
 DivyaBugatha_AdNabu_QA_Assignment % python3 -m pytest -s tests/testSearchAndAddToCart.py
================================================================= test session starts =================================================================
platform darwin -- Python 3.9.6, pytest-8.4.2, pluggy-1.6.0
rootdir: /Users/sairoshita/Documents/DivyaBugatha_AdNabu_QA_Assignment
collected 1 item                                                                                                                                      

tests/testSearchAndAddToCart.py Product added to cart successfully
.

================================================================== warnings summary ===================================================================
../../Library/Python/3.9/lib/python/site-packages/urllib3/__init__.py:35
  /Users/sairoshita/Library/Python/3.9/lib/python/site-packages/urllib3/__init__.py:35: NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+, currently the 'ssl' module is compiled with 'LibreSSL 2.8.3'. See: https://github.com/urllib3/urllib3/issues/3020
    warnings.warn(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
============================================================ 1 passed, 1 warning in 7.59s =============================================================
sairoshita@Sais-MacBook-Air DivyaBugatha_AdNabu_QA_Assignment % 
