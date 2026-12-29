# \# UptimeWatch - Website Uptime Monitor

# 

# A beginner-friendly Python application that monitors website availability, HTTP status codes, and response times.

# 

# \## Project Overview

# 

# UptimeWatch is a command-line website monitoring tool written in Python.

# 

# It reads website URLs from a configuration file, sends HTTP requests, measures response times, and reports whether each website is UP or DOWN.

# 

# \## Features

# 

# \- Monitor multiple websites

# \- Measure response times in milliseconds

# \- Display HTTP status codes

# \- Identify UP and DOWN websites

# \- Handle connection errors and timeouts

# \- Use a 5-second request timeout

# \- Return exit codes for automation

# \- Configure websites without modifying Python code

# 

# \## Technologies Used

# 

# \- Python 3.11

# \- Requests library

# \- Git

# \- GitHub

# \- Windows Command Prompt

# 

# \## Project Structure

# 

# ```text

# UptimeWatch/

# |

# |-- check.py

# |-- sites.txt

# |-- requirements.txt

# |-- .gitignore

# |-- README.md

# |

# `-- screenshots/

# &#x20;   `-- output.png

# ```

# 

# \## Installation

# 

# \### 1. Clone the Repository

# 

# ```bash

# git clone https://github.com/YOUR-USERNAME/UptimeWatch.git

# ```

# 

# Replace YOUR-USERNAME with your GitHub username.

# 

# \### 2. Navigate to the Project

# 

# ```bash

# cd UptimeWatch

# ```

# 

# \### 3. Install Dependencies

# 

# ```bash

# python -m pip install -r requirements.txt

# ```

# 

# \## Configuration

# 

# Edit `sites.txt` to add or remove websites.

# 

# Example:

# 

# ```text

# https://www.google.com

# https://www.microsoft.com

# https://www.github.com

# https://www.python.org

# https://www.wikipedia.org

# https://fake-website-12345.invalid

# ```

# 

# Each URL must be entered on a separate line.

# 

# \## Running the Application

# 

# Execute:

# 

# ```bash

# python check.py

# ```

# 

# The script displays:

# 

# \- Website URL

# \- UP or DOWN status

# \- HTTP status code

# \- Response time in milliseconds

# 

# \## HTTP Status Codes

# 

# | Status Code | Meaning | UptimeWatch Result |

# |---|---|---|

# | 200 | OK | UP |

# | 301 | Moved Permanently | UP |

# | 403 | Forbidden | DOWN |

# | 404 | Not Found | DOWN |

# | 500 | Internal Server Error | DOWN |

# 

# Requests follows HTTP redirects by default, so the displayed status is normally the final response status.

# 

# \## Exit Codes

# 

# The application returns:

# 

# | Exit Code | Meaning |

# |---|---|

# | 0 | All websites are UP |

# | 1 | One or more websites are DOWN, or configuration failed |

# 

# To verify the exit code in Windows Command Prompt:

# 

# ```cmd

# python check.py

# echo %errorlevel%

# ```

# 

# \## Error Handling

# 

# The application uses:

# 

# ```python

# requests.get(url, timeout=5)

# ```

# 

# This prevents a request from waiting indefinitely.

# 

# Connection errors, invalid URLs, and timeouts are handled using:

# 

# ```python

# requests.exceptions.RequestException

# ```

# 

# A failed website does not stop the remaining checks.

# 

# \## Screenshots

# 

# \### Website Monitoring Output

# 

# !\[UptimeWatch Output](screenshots/output.png)

# 

# \## Learning Outcomes

# 

# Through this project, I learned:

# 

# \- Python scripting fundamentals

# \- HTTP requests and status codes

# \- Website availability monitoring

# \- Response time measurement

# \- Exception handling

# \- Exit codes

# \- Git version control

# \- GitHub repository management

# \- Technical documentation

# 

# \## Future Improvements

# 

# \- JSON output using argparse

# \- CSV report generation

# \- Automated monitoring using GitHub Actions

# \- Email notifications

# \- Historical uptime tracking

