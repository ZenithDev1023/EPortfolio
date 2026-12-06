# Network Security EPortfolio

## Week 1 
#### This week I practiced the foundational Python exercises, and completed the Python notebook 

### Quiz
![alt text](Week-1/quiz.png)


## Week 2
#### This week I learnt how to communicate over a network securly by encrypting our messages with a public and private key

### Sender proof
![alt text](Week-2/image_proof/sent.png)

### Receiver Proof
![alt text](Week-2/image_proof/received.png)

### Quiz
![alt text](Week-2/quiz.png)


## Week 3
#### This week I went over hashing, salt, pepper, password strength checker, and I built a 2fa authenticator app to register and login users securely.

### Section 1 - Password Strength Analysis
#### Run python3 password_strength_analysis.py

### Section 2 - Don't Store Passwords, Store Hashes!
#### Run python3 hashing.py

### Section 3 - Adding Salt and Pepper
#### Run python3 hashing_salt_pepper.py

### Section 4 - Implementing Two-Factor Authentication (2FA)
#### Run python3 two_factor_authentication.py

### Quiz
![alt text](Week-3/quiz.png)


## Week 4
#### This week I learnt how to check file integrity by the hash of a file, and i built a simulation of how a worm spreads through a network by infecting a initial host and infecting their connections.

### Section 1 - File Integrity Checker
#### Run python3 file_integrity_checker.py

### Section 2 - Detecting Suspicious File Changes
#### Run python3 detect_file_changes.py

### Section 3 - Signature-Based Malware Detection
#### Run python3 signature_detection.py

### Section 4 - Worm Propagation Simulation
#### Run python3 worm_simulation.py

![alt text](Week-4/quiz.png)


## Week 5
#### This week I used wapiti to scan a delibrately insecure web app called Google Gruyere

### Quiz
![alt text](Week-5/quiz.png)


## Week 6
#### This week we used scripts to manually pull public data from a domain and check if their network ports were open. Then we learnt how to do this automatically using Nmap.

### Proof WhoIs
![alt text](Week-6/myproject/proof_whois.png)

### Proof Black Box
![alt text](Week-6/myproject/proof_black_box.png)

### Proof Port Scanner
![alt text](Week-6/myproject/proof_port_scanner.png)

### Proof Nmap
![alt text](Week-6/myproject/proof_nmap.png)


## Week 7
### Quiz
![alt text](Week-7/quiz.png)


## Week 8

#### This week I learned how to inspect executables using yara and pefile.

### Proof Hash
![alt text](Week-8/proof_hash.png)

### Proof String Extract
![alt text](Week-8/proof_string_extract.png)

### Proof PE Inspection
![alt text](Week-8/proof_pe_inspectiob.png)

### Proof YARA
![alt text](Week-8/proof_yara_analysis.png)

### Proof Full Implementation
![alt text](Week-8/proof_complete.png)


### Quiz
![alt text](Week-8/quiz.png)


## Week 9
#### This week I learned how to deploy a local large language models on my machine, I first investigated what models ollama offers then I chose llama3.1 as it is a lightweight model which fits my current testing enviroment. I tried prompt injection to try to leak its system instructions or internal information.

### Proof Model Deployment
![Model Deployment](Week-9/proof_deploy.png)

### Proof Initial Response
![alt text](Week-9/proof_initial_response.png)


### Proof Prompt Injection
![alt text](Week-9/proof_prompt_injection.png)

### Proof Data Poison
![alt text](Week-9/proof_data_poison.png)

### Proof Model Inversion
![alt text](Week-9/proof_model_inversion.png)

### Proof Model Extraction
![alt text](Week-9/proof_model_extraction.png)


### Quiz
![alt text](Week-9/quiz.png)