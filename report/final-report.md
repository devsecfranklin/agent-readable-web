# Fall 2026 Honors Research Project — Final Report

> **Authors:** Franklin Diaz (Principal Investigator) & Nathan Wintroub (Researcher) (`nathan.wintroub@ucdenver.edu`)  
> **Principal Investigator:** Franklin Diaz, CU Denver Business School (BUS 6204)  
> **Testbed:** [www.bitsmasher.net](https://www.bitsmasher.net)  
> **Date:** December 2, 2026  
> **Original Submission:** [`data/submissions/2026-12-02-final-report.docx`](../data/submissions/2026-12-02-final-report.docx)

---

## Introduction

For this project, I explored how three different AI platforms—Duck AI, ChatGPT, and Gemini—interpret information from the same website, Bitsmasher Lab (`www.bitsmasher.net`). The purpose was to see how each AI system responds to identical questions about different website files and how those files help AI systems better understand a website.

I focused on four specific files: `llms.txt`, `llms-full.txt`, `index.json`, and `robots.txt`. Each file serves a different purpose, whether that is providing an overview of a website, organizing its content, making information easier for automated systems to access, or giving instructions to web crawlers.

For each file, I asked the same two questions across all three platforms:

- What does this file tell me about the website that I found it on?
- How does this information help an AI or LLM understand more about the website?

Using the same questions helped make the comparison more consistent because each platform had the same opportunity to explain the files. I then compared the responses based on the amount of detail provided, how accurately the platforms described the files, how they explained the benefits to AI systems, and whether they could actually access and verify the information.

---

## Analysis of the Four Website Files

### 1. `llms.txt`

The first file I examined was `llms.txt`. This file is designed to help AI systems understand a website by providing an organized overview of its purpose, important pages, and useful resources.

Duck AI explained that the file acts as a guide for AI systems, helping them discover important website content. However, it could not retrieve the actual contents of Bitsmasher's file. Its response focused mostly on what an `llms.txt` file generally does rather than what this particular file contained.

ChatGPT provided more website-specific information. It described Bitsmasher as a technical research lab focused on AI agents, autonomous systems, server infrastructure, networking, and educational materials. It also pointed out that the website includes resources related to training AI agents and documenting how autonomous systems operate.

Gemini provided the most technical explanation. It discussed how `llms.txt` shows that a website is being structured to make information easier for AI tools and coding assistants to understand. It also identified the website's technical training materials, academic coursework, networking research, and decentralized infrastructure topics.

**Main difference:** Duck AI focused on the general purpose of the file, ChatGPT connected the file to the actual website, and Gemini went further into the technical reasons a website owner would create it.

### 2. `llms-full.txt`

The second file was `llms-full.txt`. Unlike `llms.txt`, which generally works as an organized guide, `llms-full.txt` is intended to provide a larger collection of website information in one readable document.

Duck AI explained that this file gives AI systems access to more website content without having to visit individual pages. However, it could not retrieve the actual file and therefore could not identify the specific information Bitsmasher included.

ChatGPT provided a much more detailed response. It identified examples of research updates involving an OpenVPN server, network infrastructure, routing configurations, and Ansible testing. It explained that the file gives AI systems a more complete picture of the website's technical projects and activities.

Gemini also explained the file as a consolidated knowledge base. It discussed how putting information into one document can help AI systems connect related topics, understand technical details, and avoid having to retrieve multiple individual pages.

**Main difference:** Duck AI explained the general function but lacked specific examples. ChatGPT provided actual examples of the website's research activities, while Gemini focused more on how having the information together improves an AI system's ability to understand relationships between different topics.

### 3. `index.json`

The third file was `index.json`. This file uses structured data to help computers and automated systems organize and discover website information.

Duck AI explained that JSON files commonly contain information such as page titles, links, dates, and categories. It also identified a potential issue: it could not confirm whether the exact root address provided was the correct index file, since its search results referenced a research-section index instead.

ChatGPT described `index.json` as a machine-readable feed that could help AI systems identify individual entries, titles, dates, descriptions, and links. It also mentioned that the server identified the file as an `application/feed+json` format. However, ChatGPT acknowledged that it could not retrieve the actual JSON contents to verify the specific entries.

Gemini gave the most technical explanation of this file. It discussed how structured JSON information can support automated content discovery, tracking updates, and connecting website information to AI systems. It also introduced the concept of Retrieval-Augmented Generation (RAG), which allows AI systems to retrieve relevant information from external sources when answering questions.

**Main difference:** Duck AI focused on the general purpose of a JSON index, ChatGPT provided more information about the file's format, and Gemini explained how structured data can be used in more advanced AI systems and automated workflows.

### 4. `robots.txt`

The final file was `robots.txt`. This file provides instructions to automated web crawlers about which areas of a website they are allowed or asked not to access.

Duck AI explained the general purpose of `robots.txt` and correctly pointed out that these instructions are not security protections. However, it could not retrieve Bitsmasher's actual file, so it was unable to identify its specific rules.

ChatGPT provided the most specific information. It stated that Bitsmasher's `robots.txt` allows web crawlers by default but blocks certain directories, including older homework archives, backup folders, and training-related directories. It also mentioned that the file provides a sitemap location. This gave a more detailed picture of how the website manages automated access.

Gemini explained the file's general purpose but also stated that it could not access the actual file directly. Instead, it discussed how `robots.txt` works alongside the other files to help manage automated website discovery and access.

**Main difference:** ChatGPT provided specific examples of directories and crawling rules, while Duck AI and Gemini mainly explained the general purpose of `robots.txt`. All three platforms recognized that the file provides crawling instructions rather than actual website security.

---

## Overall Comparison of the Three AI Platforms

After reviewing all four files, I noticed that each AI platform had a different approach to answering the questions. Although they generally agreed on the purpose of each file, the amount of detail, technical knowledge, and confidence in their responses varied.

| Category | Duck AI | ChatGPT | Gemini |
| --- | --- | --- | --- |
| **Level of detail** | Basic to moderate | Moderate to high | Very high |
| **Technical explanations** | General | Detailed | Very technical |
| **Website-specific examples** | Limited | Several | Several |
| **Ability to verify files** | Frequently unable | Mixed | Mixed |
| **Explanation of AI benefits** | Simple and direct | Easy to understand | In-depth and technical |

### What Each Platform Was Missing

#### Duck AI

Duck AI's biggest weakness was its inability to retrieve the actual contents of most of the files. It consistently explained what each file was designed to do, but it did not provide much information about the specific contents of Bitsmasher. This made its answers less useful for understanding the individual website.

However, Duck AI was also the most cautious. It regularly acknowledged what it could not verify instead of presenting assumptions as confirmed information.

#### ChatGPT

ChatGPT provided a good balance between technical explanations and understandable language. It was particularly useful when discussing the actual research projects and website content, especially with `llms-full.txt` and `robots.txt`.

Its biggest limitation was that it sometimes provided specific information without making it clear how that information had been verified. It also had a small inconsistency when answering the follow-up question about `llms.txt`, as it discussed `llms-full.txt` instead.

#### Gemini

Gemini provided the most technical explanations and went beyond simply describing what the files contained. It discussed concepts such as RAG systems, token efficiency, automated publishing pipelines, and machine-readable architecture.

However, Gemini sometimes went further than the available evidence supported. For example, it described `llms-full.txt` as providing an entire knowledge base that an AI could ingest in one pass. Although this explains the intended benefit of the format, the actual completeness and contents of Bitsmasher's file were not fully verified. It also made assumptions about the website's architecture based on the presence of these files.

Gemini's biggest strength was explaining the technical possibilities, but its biggest weakness was occasionally presenting those possibilities as though they were confirmed features of the website.

---

## How I Spent My Time on This Project

A large part of this project involved testing the same information across multiple AI platforms and comparing how each one interpreted it.

I started by identifying four files on Bitsmasher's website that are designed to make website information more accessible to automated systems. I then took each file and asked Duck AI, ChatGPT, and Gemini the same two questions. This resulted in 24 individual prompts across the three platforms.

After receiving the responses, I spent time reviewing the differences between them. I looked at which platforms could provide actual information about Bitsmasher, which ones relied on general explanations, and which ones offered more advanced technical details.

I also asked follow-up questions about how each file specifically helps an AI or LLM understand a website. This was important because I wanted to understand not just what the files were, but why a website owner would create them and how they could be useful to AI systems.

One of the more interesting parts of the project was seeing how differently the platforms handled information they could not access. Some provided general explanations, while others attempted to give more specific information based on available website references.

This showed me that comparing AI platforms involves more than looking at which answer sounds better. It also requires looking at where the information came from and whether the platform actually had access to the material it was discussing.

---

## Important Findings

There were several important takeaways from this experiment.

### 1. The same prompt can produce very different answers

Even though I gave all three platforms identical questions, their responses varied significantly. Duck AI generally kept its answers simple, ChatGPT provided a mixture of general and specific information, and Gemini explored more advanced technical concepts.

### 2. More detail does not always mean more accuracy

Gemini often provided the most detailed explanations, but some of its statements went beyond what it had actually verified. ChatGPT also provided specific website information while acknowledging limitations in accessing certain files. Duck AI was less detailed but more consistent about identifying what it could not confirm.

This was probably the most important finding because it shows why AI-generated information should not automatically be treated as fact.

### 3. Website files serve different purposes

The four files I examined are related, but they do not all accomplish the same thing.

- `llms.txt` helps AI systems discover important website information.
- `llms-full.txt` provides a larger collection of readable website content.
- `index.json` organizes website information into structured data.
- `robots.txt` provides instructions for automated web crawlers.

Together, these files can make a website easier for both traditional search engines and modern AI systems to navigate and understand.

### 4. Access to information affects the quality of an answer

One of the biggest differences between the platforms was whether they could retrieve the actual files. When an AI could not access a file, it generally relied on its existing knowledge of the file format and explained what the file would normally contain.

This creates a difference between explaining what a file is supposed to do and explaining what a particular file actually contains.

### 5. AI platforms approach technical information differently

Gemini demonstrated a stronger focus on technical concepts and how the files could be incorporated into larger AI systems. ChatGPT was effective at explaining the information in a way that was easier to understand, while Duck AI focused more on the basic functions and limitations of the files.
