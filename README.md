# Publishing Open AI Projects

![Version: v1.0](https://img.shields.io/badge/version-v1.0-blue.svg)
![Status: Published](https://img.shields.io/badge/status-published-brightgreen.svg)

*Accessibility verified: screen-reader friendly, plain-language compliant*

Built as part of the [Applied AI Innovation and Research Enablement (AIRE) program](https://github.com/aire-program).

Open publishing strengthens collaboration, transparency, and trust in AI research and teaching. Putting files online is only part of it. People also need to know what the project does, where the data came from, how well it works, and what they are allowed to do with it.

In this tutorial, you publish an AI project on GitHub. You check what is safe to share, upload your files, and write clear documentation, with help from GitHub Copilot if you want it. You add a license, a data and model card, credits, and instructions for repeating your results. The project stays private until you have checked everything. Then you make it public.

You can do every step in your web browser. If you do not have a project of your own, use the small sample project provided.

## What You’ll Learn
- Check a project for private data, passwords, and material you do not have the right to share.  
- Choose and add an **open license** that says how others may reuse your work.  
- Document data, workflows, and AI models in a README and a **data and model card**.  
- Use **GitHub Copilot** to draft documentation, and check what it writes.  
- Write instructions that let someone else repeat your results.  
- Reflect on responsible openness and credit in [`/deliverables/REFLECTION.md`](deliverables/REFLECTION.md).

## Words You’ll See
- **Repository (repo):** a project’s home on GitHub. It holds the files and their full history.  
- **Commit:** a saved change, with a short message that says what you did.  
- **README:** the page visitors see first. It explains what the project is and how to use it.  
- **License:** the terms that say how other people may use your work.  
- **Data and model card:** a short document that says where the data came from, what the model is for, how well it works, and where it can go wrong.  

## Tools You’ll Use
- **GitHub**, in your web browser.  
- **Optional: GitHub Copilot**, to help draft your README. There is a [free plan with a monthly limit](https://github.com/features/copilot/plans).  
- **Optional: GitHub Codespaces**, to edit and run code in your browser. See [Work in a Codespace](#work-in-a-codespace-optional).  

## Prerequisites
- A free GitHub account. If you do not have one, [sign up](https://github.com/signup).  
- An AI project to publish, such as a dataset, a model, a notebook, a set of prompts, or teaching material. It does not need to be finished.  
- It helps to have done [GitHub Collaboration Basics](https://github.com/applied-ai-literacy/tutorial-github-collaboration) first, but you do not have to.  

### No project of your own? Use the sample
The [`sample-project`](https://github.com/applied-ai-literacy/tutorial-open-ai-projects/tree/main/sample-project) folder has two small files:

- [`object_descriptions.csv`](sample-project/object_descriptions.csv): 24 invented descriptions of museum objects, each marked as ceramics, textiles, or metalwork.  
- [`classify.py`](sample-project/classify.py): a short Python program that learns from the descriptions and suggests a category for an object.  

To get it, [download this tutorial as a ZIP file](https://github.com/applied-ai-literacy/tutorial-open-ai-projects/archive/refs/heads/main.zip) and unzip it. You will find the `sample-project` folder inside. The download also has the templates used in Steps 6, 7, and 9.

## Hands-On Build

### Step 1 – Check What You Can Share

**What:** Go through your files on your own computer before you upload anything. If you are using the sample project, it is safe to share, but read the list anyway.

1. **People.** Look for names, email addresses, student records, interview recordings, and anything else that could identify someone. Remove it, or leave the file out.
2. **Consent.** Check that the people involved agreed to public sharing, not only to taking part.
3. **Rights.** Check that you are allowed to share each dataset, image, text, and model. Look for its license or terms of use.
4. **Communities.** If material comes from or describes a community, find out whether it has its own rules about sharing.
5. **Passwords and keys.** Search your code and notebooks for passwords and API keys. An API key is a code that lets a program use your account. Remove any you find. Leave out files called `.env`, which often hold them.
6. **Notebook outputs.** Notebooks save their results. Clear any output that shows private data.
7. Put everything that passes into one folder.

**Why:** Once something is public, other people can copy it. Deleting a file later does not remove it from the repository’s history or from anyone’s copy.

**Validate:** You have one folder that holds only files you have the right to share.

> **Did you already share a password or key?** Cancel it with the service that issued it, then make a new one. Deleting the file is not enough.

> **Something you cannot share?** You can still publish the rest. In your README, say what is missing, why, and whom to ask about access.

### Step 2 – Create a Private Repository

**What:** Make a home for the project that only you can see for now.

1. Sign in to [GitHub](https://github.com).
2. In the upper-right corner of any page, click the plus sign (**+**), then click **New repository**.
3. Under **Repository name**, type a clear name with no spaces, such as `museum-object-classifier`.
4. Under **Description**, type one sentence that says what the project does.
5. Choose **Private**. You will make it public in Step 10.
6. Turn on **Add README**.
7. Click **Create repository**.

**Why:** Starting in private gives you time to finish the documentation and check your files before anyone else sees them.

**Validate:** The repository’s page opens. It is marked **Private** and shows a file called `README.md`.

### Step 3 – Upload Your Project Files

**What:** Add the files you checked in Step 1.

1. Above the list of files, click **Add file**, then **Upload files**.
2. Drag your project folder onto the page. For the sample, drag the whole `sample-project` folder.
3. Wait until every file is listed.
4. Under **Commit changes**, type a short message, such as `Add project files`.
5. Leave the option to commit directly to the `main` branch selected, then click **Commit changes**.

**Why:** Sharing the data and code behind a result lets other people check it and build on it.

**Validate:** Your folder appears on the **Code** tab. Click it to see your files.

> **Size limits:** Files uploaded in the browser can be up to 25 MB each. GitHub does not accept ordinary files over 100 MB. Publish large datasets and models in a repository made for them, such as [Zenodo](https://zenodo.org) or [Hugging Face](https://huggingface.co), and link to them from your README.

### Step 4 – Write Your README

**What:** Explain your project to someone who has never heard of it. You can write the README yourself, or ask Copilot for a first draft and correct it.

To get a draft from Copilot:

1. Go to [github.com/copilot](https://github.com/copilot).
2. Below the prompt box, open the menu that says **Chat**. Under **Work in a repository**, choose your repository.
3. Copy this prompt into the box and press **Enter**:

   ```text
   Read the files in this repository and draft a README in Markdown.
   Use these headings: What this project does, Data, Methods,
   Results, Limits and ethical considerations.
   Write in plain language for readers who are not programmers.
   Use only what is in the files. Where something is missing,
   write TO DO instead of guessing.
   Show the draft in this chat, and do not change any files.
   ```

4. Copy the draft. If Copilot offers to create a pull request, ignore the offer. You will add the text yourself.

To add the text to your repository:

1. On your repository’s **Code** tab, click **README.md**.
2. Click the pencil icon (**Edit file**).
3. Paste the draft, or write your own text under the five headings in the prompt.
4. Compare every statement with your files. Correct mistakes, fill in each TO DO, and delete anything you cannot confirm.
5. Click **Preview** to check how it looks.
6. Click **Commit changes...**, type `Write the README`, then click **Commit changes**.

**Why:** Clear documentation makes your project useful to people outside your field. Copilot can save time, but it can also describe data, results, or methods that do not exist. Your name is on the project, so the facts are your responsibility.

**Validate:** The README covers the project’s purpose, data, methods, results, and limits. No TO DO is left, and you can point to a file or source for every fact.

> **Using the sample?** Check that the README says the descriptions are invented, that there are 24 of them, and that the program got 21 of 24 right. If the draft gives a different result, or none, correct it.

### Step 5 – Add a License

**What:** Tell people how they may reuse your work.

1. Choose a license:

   - **MIT** is common for code. People must keep your copyright notice and the license text.
   - **CC BY 4.0** is common for data, writing, and images. People must credit you, link to the license, and say what they changed.
   - **CC0 1.0** is for data you want to be free of conditions. You give up your rights as far as the law allows.

2. On the **Code** tab, click **Add file**, then **Create new file**.
3. In the file name box, type `LICENSE` in capital letters.
4. **For MIT or CC0:** click **Choose a license template** and pick the license. Fill in the year and your name if GitHub asks for them, then click **Review and submit**.
5. **For CC BY 4.0:** it is not in GitHub’s list. Copy the full text from the [CC BY 4.0 page on Choose a License](https://choosealicense.com/licenses/cc-by-4.0/) and paste it into the file.
6. Click **Commit changes...**, type `Add a license`, then click **Commit changes**.
7. If your code and data need different licenses, add a **License** section to your README. Say which license covers which files, and link to each one.

**Why:** Without a license, people do not have clear permission to reuse your work, even when they can see it.

**Validate:** `LICENSE` appears in the main list of files, not inside a folder. It holds the license’s full, official text.

> **Do not ask Copilot to write the license.** It may change the wording, and that can change the legal meaning. Use the official text.

> **You can only license what is yours.** Data, images, and models made by other people keep their own terms. If your employer or funder has rules about ownership, check them first.

### Step 6 – Create a Data and Model Card

**What:** Describe the data and the model in one short document.

1. Open the [data and model card template](templates/DATA_MODEL_CARD.md) and copy its text.
2. In your repository, click the **Code** tab, then **Add file**, then **Create new file**.
3. In the file name box, type `DATA_MODEL_CARD.md`.
4. Paste the template and replace each prompt with your own answer. If you do not know something, say so.
5. Click **Commit changes...**, type `Add the data and model card`, then click **Commit changes**.

For a finished example, see the [card for the sample project](examples/DATA_MODEL_CARD.md).

**Why:** A card helps people decide whether your data or model suits their purpose. It also warns them about uses that could cause harm.

**Validate:** The card says where the data came from, what the model is for, how you tested it, what the results were, and what it should not be used for.

> **No model of your own?** If you used a service such as ChatGPT or Copilot, name it. Give the version if you know it and the date you used it, and include your prompts.

> **Learn more:** Hugging Face has guides to [model cards](https://huggingface.co/docs/hub/model-cards) and [dataset cards](https://huggingface.co/docs/hub/datasets-cards). The idea comes from the paper [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993).

### Step 7 – Credit People and Sources

**What:** Name everyone who contributed, and tell readers how to cite the project.

1. On the **Code** tab, click **README.md**, then the pencil icon.
2. Add a section called **Acknowledgments**. List each contributor and what they did, and each source of data, code, or models with a link. Ask people before you name them.
3. If you used AI tools, say which ones and what for.
4. Click **Commit changes...**, type `Add acknowledgments`, then click **Commit changes**.
5. Open the [citation template](https://github.com/applied-ai-literacy/tutorial-open-ai-projects/blob/main/templates/CITATION.cff) and copy its text.
6. In your repository, click **Add file**, then **Create new file**. Type `CITATION.cff` as the file name.
7. Paste the template and replace the example details with your own. Keep the quotation marks.
8. Click **Commit changes...**, type `Add citation details`, then click **Commit changes**.

**Why:** Fair credit is part of academic integrity. A citation file saves readers from guessing how to cite you.

**Validate:** The README names each contributor and source. On the **Code** tab, a **Cite this repository** link appears on the right side of the page. Click it and check your name, the title, and the year.

### Step 8 – Explain How to Reproduce Your Results

**What:** Write instructions that someone else can follow without asking you.

1. Edit **README.md** again and add a section called **How to Reproduce**.
2. Say what people need: the program, its version, and any extra packages.
3. List the steps in order, with the exact commands.
4. Say what result they should see. For the sample project, you could write:

   ```markdown
   ## How to Reproduce

   You need Python 3.8 or later. There is nothing else to install.

   1. Download this repository and unzip it.
   2. Open a terminal in the unzipped folder.
   3. Run `python3 sample-project/classify.py`.
      On Windows, type `python` instead of `python3`.

   You should see three wrong guesses, then `Correct: 21 of 24`.
   ```

5. Commit the change with the message `Add steps to reproduce`.
6. Test the instructions. On the **Code** tab, click **Code**, then **Download ZIP**. Unzip it in a new place and follow your own steps exactly. You can also test them [in a codespace](#work-in-a-codespace-optional).
7. Fix anything that did not work.

**Why:** A result that other people can repeat is easier to trust, correct, and extend.

**Validate:** You followed the instructions from a fresh copy and got the result you described.

> **Results that change each time?** Many AI tools give a different answer to the same prompt. Save some of the actual outputs in your repository, and say how much readers should expect theirs to differ.

### Step 9 – Reflect on Responsible Openness

**What:** Describe how you balanced openness with privacy, consent, and intellectual property.

1. Open the [reflection template](deliverables/REFLECTION.md) and copy its text.
2. In your repository, click **Add file**, then **Create new file**.
3. In the file name box, type `deliverables/REFLECTION.md`. The slash makes a folder called `deliverables`.
4. Paste the text and replace the prompts with your own notes. This file will be public too, so leave out private details.
5. Click **Commit changes...**, type `Add reflection`, then click **Commit changes**.

**Why:** Reflection helps you line up open publishing with responsible research practice.

**Validate:** The reflection names at least one thing you chose to share or hold back, and says why.

### Step 10 – Check Everything and Make It Public

**What:** Look over the whole project once more, then publish it.

1. Open every file in the repository. Use the list in Step 1 again.
2. Go through the [Responsible AI Checklist](#responsible-ai-checklist) below.
3. **If you committed something private at any point,** do not make this repository public, because the file is still in its history. Create a new repository and upload only the clean files.
4. Under your repository name, click **Settings**. If you do not see it, open the menu with three dots first.
5. Scroll down to **Danger Zone**. Beside **Change repository visibility**, click **Change visibility**.
6. Choose to make the repository public. Read the effects and confirm each message. The last button is **Make this repository public**.
7. Copy the repository’s web address and open it in a private browser window, where you are not signed in.

**Why:** Making a project public is easy to do and hard to undo. Anyone can copy a public repository.

**Validate:** The repository opens in the private window. You can read the README, the license, and the card.

> **Need a permanent link for a paper?** A GitHub address can change or disappear. Zenodo can save a copy of a public repository and give it a DOI, which is a permanent identifier. See GitHub’s guide to [referencing and citing content](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content).

## Work in a Codespace (Optional)
[GitHub Codespaces](https://docs.github.com/en/codespaces) opens your repository in a full editor in your browser, on a computer that GitHub runs. Python is already installed. Use it to edit several files at once, or to test your code without setting up your own computer. Personal accounts include a free amount of use each month.

1. On your repository’s **Code** tab, click **Code**, then the **Codespaces** tab, then the plus sign (**+**).
2. Wait for the editor to open. Your files are listed on the left.
3. To run the sample project, click in the **Terminal** at the bottom, type this command, and press **Enter**:

   ```bash
   python3 sample-project/classify.py
   ```

4. **Save your changes to GitHub.** Open **Source Control** on the left side, type a message, then open the menu beside **Commit** and choose **Commit & Push**. Until you do this, your changes are only in the codespace.
5. When you finish, go to [github.com/codespaces](https://github.com/codespaces). Open the menu with three dots beside your codespace and click **Stop codespace**, so that it does not use up your free time.

## Responsible AI Checklist
| Principle | Open Research Question |
|------------|------------------------|
| **Bias** | Does releasing the model or dataset introduce potential bias exposure? |
| **Consent** | Were all contributors and data providers informed of open publication? |
| **Provenance** | Is data origin, transformation, and authorship clearly documented? |
| **Accessibility** | Can your repository and documentation be accessed by assistive technologies? |
| **Contextual Risk** | Could open distribution lead to misuse or misinterpretation? |

## Validate & Troubleshoot
- **Copilot is not responding?** You may have reached the monthly limit of your plan. You can write the README without it.  
- **Copilot is not available?** Your school or employer may have turned it off for your account.  
- **Copilot describes the wrong project?** Check that you chose your repository below the prompt box.  
- **License unclear?** [Choose a License](https://choosealicense.com) explains the options in plain language.  
- **A file is too large to upload?** Publish it on Zenodo or Hugging Face and link to it. If it has to be in the repository, look into [Git Large File Storage](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage).  
- **No “Cite this repository” link?** Check that the file is called `CITATION.cff`, is not inside a folder, and still has its quotation marks and indents.  
- **Formatting looks wrong?** Edit the file and click **Preview** to check it before you commit.  
- **You cannot make the repository public?** If it belongs to an organization, its owners may have limited who can do this.  
- **Changes made in a codespace are missing on GitHub?** Use **Commit & Push** in the codespace.  

## Deliverable Checklist
- [ ] Files checked for private data, permissions, passwords, and keys.  
- [ ] AI project files uploaded and organized.  
- [ ] README, LICENSE, and DATA_MODEL_CARD.md completed.  
- [ ] Contributors and sources credited, and CITATION.cff added.  
- [ ] “How to Reproduce” tested from a fresh copy.  
- [ ] Reflection saved to `/deliverables/REFLECTION.md`.  
- [ ] Repository made public and checked while signed out.  

© 2025 Ethan Watrall. Licensed under the MIT License.
