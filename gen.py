#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-20"
ACTIVE_SINCE = "2026-10-21"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft Azure', 'Awesome-Craft-Azure', 'A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Microsoft365', 'Awesome-Craft-Microsoft365', 'A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft Azure"
SLUG = "Awesome-Craft-Azure"
TAGLINE = "A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools."
SVG = "craft-azure.svg"
SVG_ALT = "Pixel-art night workshop with a resource rack, a template bench and a container grid, labelled CRAFT AZURE"
LEAD = (
    "Azure is a proprietary cloud, and most of the tools here need a paid Azure subscription to deploy or "
    "manage resources. This list covers open-source tooling: official SDKs and CLIs, Bicep and other "
    "infrastructure-as-code projects, Functions and Container Apps tooling, local emulators, AKS and "
    "portable cloud-native tools, Azure AI samples, cost and governance, and security posture projects. "
    "Semantic Kernel is listed in Awesome Craft Copilot. Prowler, which also covers Azure, is listed in "
    "Awesome Craft Cybersecurity. Offensive tools that target Azure subscriptions are flagged as "
    "authorized testing only. Phishing kits and token-theft tools aimed at other people's subscriptions "
    "are not listed. Every GitHub entry below was checked on 2026-11-20."
)
LICENCE_NOTE = (
    "Read each project licence before you use it with an Azure subscription. Mixed-licence repositories, "
    "non-OSI licences and tools that need a paid subscription are flagged in the entry text."
)

INTRO = {
    "SDKs and CLIs": (
        "The Azure SDKs and CLIs talk to Azure Resource Manager and other Azure APIs, which need an Azure "
        "subscription and credentials. Bicep is listed under Infrastructure as code.\n"
    ),
    "Infrastructure as code": (
        "Azure Verified Modules (AVM) are the current official module standard for Bicep and Terraform on Azure. "
        "The Azure Landing Zones Bicep modules are the classic Bicep implementation of that architecture.\n"
    ),
    "Functions, Container Apps and emulators": (
        "Azurite emulates Azure Storage locally. The Cosmos DB emulator image is for local development and is "
        "not the production service. These tools still target Azure APIs and, once you deploy, a subscription.\n"
    ),
    "AKS and cloud-native tools": (
        "AKS Engine is archived; Cluster API Provider Azure and the official AKS repository are the current "
        "starting points. KEDA, Dapr and Radius are portable projects that are commonly used on AKS, not Azure-only.\n"
    ),
    "Azure AI samples": (
        "These samples use Azure OpenAI, Azure AI Foundry or related Azure AI services, which are commercial "
        "and need a subscription. Semantic Kernel is listed in Awesome Craft Copilot.\n"
    ),
    "Cost, governance and learning": (
        "The Cloud Adoption Framework and Azure landing-zone repositories are guidance and templates, not a hosted service.\n"
    ),
    "Security posture and identity": (
        "Prowler also covers Azure and is listed in Awesome Craft Cybersecurity. Offensive tools are flagged "
        "as authorized testing only.\n"
    ),
}

C = [
    (
        "SDKs and CLIs",
        None,
        [
            (
                "AutoRest",
                "Azure/autorest",
                "An OpenAPI specification code generator that supports C#, PowerShell, Go, Java, Node.js, TypeScript and Python. The README states that AutoRest is deprecated and will be retired on 1 July 2026",
            ),
            (
                "AzCopy",
                "Azure/azure-storage-azcopy",
                "A command-line utility for copying blobs or files to and from Azure Storage, and between storage accounts",
            ),
            (
                "Azure CLI",
                "Azure/azure-cli",
                "The official command-line interface for managing Azure resources, installable on Windows, macOS and Linux, and also available as a Docker image",
            ),
            (
                "Azure Developer CLI",
                "Azure/azure-dev",
                "A developer command-line tool (azd) that provides a set of commands for deploying applications to Azure using a repeatable, template-driven workflow",
            ),
            (
                "Azure PowerShell",
                "Azure/azure-powershell",
                "A set of PowerShell cmdlets for managing Azure resources from PowerShell. GitHub reports no standard SPDX licence; the licence file contains the Apache License 2.0",
            ),
            (
                "Azure REST API specs",
                "Azure/azure-rest-api-specs",
                "The source of truth for REST API specifications of Azure services, used to generate official Azure SDKs and documentation",
            ),
            (
                "Azure SDK for .NET",
                "Azure/azure-sdk-for-net",
                "The official Azure SDK for .NET, a collection of libraries for calling Azure services from .NET applications",
            ),
            (
                "Azure SDK for C++",
                "Azure/azure-sdk-for-cpp",
                "The official Azure SDK for C++, a collection of libraries for calling Azure services from C++ applications",
            ),
            (
                "Azure SDK for Go",
                "Azure/azure-sdk-for-go",
                "The official Azure SDK for Go, a collection of libraries for calling Azure services from Go applications",
            ),
            (
                "Azure SDK for Java",
                "Azure/azure-sdk-for-java",
                "The official Azure SDK for Java, a collection of libraries for calling Azure services from Java applications",
            ),
            (
                "Azure SDK for JavaScript",
                "Azure/azure-sdk-for-js",
                "The official Azure SDK for JavaScript and TypeScript, a collection of libraries for calling Azure services from Node.js and the browser",
            ),
            (
                "Azure SDK for Python",
                "Azure/azure-sdk-for-python",
                "The official Azure SDK for Python, a collection of libraries for calling Azure services from Python applications",
            ),
            (
                "Azure SDK for Rust",
                "Azure/azure-sdk-for-rust",
                "The official Azure SDK for Rust, a collection of libraries for calling Azure services from Rust applications",
            ),
            (
                "TypeSpec",
                "microsoft/typespec",
                "A language and compiler for describing APIs, used by Azure to define service APIs and generate client SDKs and OpenAPI descriptions",
            ),
        ],
    ),
    (
        "Infrastructure as code",
        None,
        [
            (
                "AzTfExport",
                "Azure/aztfexport",
                "A tool that exports existing Azure resources to Terraform configuration and state, using the AzureRM and AzAPI providers",
            ),
            (
                "Azure Landing Zones Bicep",
                "Azure/alz-bicep",
                "Bicep (Classic) modules that deploy the Azure Landing Zones conceptual architecture in a modular way. The README describes this as the classic Bicep implementation",
            ),
            (
                "Azure Landing Zones Enterprise-Scale",
                "Azure/Enterprise-Scale",
                "The Azure Landing Zones (Enterprise-Scale) architecture, with prescriptive guidance, Azure best practices and design principles for defining an Azure architecture",
            ),
            (
                "Azure Quickstart Templates",
                "Azure/azure-quickstart-templates",
                "A collection of Azure Resource Manager templates contributed by the community, covering common Azure deployment scenarios",
            ),
            (
                "Azure Resource Manager Template Toolkit",
                "Azure/arm-ttk",
                "A toolkit for analysing and testing Azure Resource Manager templates against coding best practices",
            ),
            (
                "Azure Verified Modules",
                "Azure/Azure-Verified-Modules",
                "The landing repository for Azure Verified Modules, the official, supported module standard for deploying Azure resources with Bicep and Terraform",
            ),
            (
                "Bicep",
                "Azure/bicep",
                "A domain-specific language and compiler for deploying Azure resources, designed as a more readable alternative to Azure Resource Manager JSON templates",
            ),
            (
                "Bicep registry modules",
                "Azure/bicep-registry-modules",
                "Bicep modules published to the public Bicep Registry, including Azure Verified Modules for Bicep",
            ),
            (
                "PSRule for Azure",
                "Azure/PSRule.Rules.Azure",
                "A set of PSRule rules that check Azure Infrastructure as Code, including Bicep and ARM templates, against the Azure Well-Architected Framework and Azure landing-zone guidance",
            ),
            (
                "Pulumi Azure Native",
                "pulumi/pulumi-azure-native",
                "The Pulumi Azure Native provider, which exposes Azure Resource Manager APIs as Pulumi resources, generated from the Azure REST API specifications",
            ),
            (
                "Template Analyzer",
                "Azure/template-analyzer",
                "A scanner that checks Azure Resource Manager and Bicep templates for security misconfiguration and best-practice issues before deployment",
            ),
            (
                "Terraform Provider AzAPI",
                "Azure/terraform-provider-azapi",
                "A Terraform provider that talks to Azure Resource Manager APIs directly, covering services and features that may not yet be in the AzureRM provider",
            ),
            (
                "Terraform Provider AzureAD",
                "hashicorp/terraform-provider-azuread",
                "The official Terraform provider for Microsoft Entra ID (Azure AD), used to manage users, groups, applications and related directory resources",
            ),
            (
                "Terraform Provider AzureRM",
                "hashicorp/terraform-provider-azurerm",
                "The official Terraform provider for Azure Resource Manager, used to manage Azure infrastructure as code",
            ),
        ],
    ),
    (
        "Functions, Container Apps and emulators",
        None,
        [
            (
                "Azure Container Apps",
                "microsoft/azure-container-apps",
                "The public repository for Azure Container Apps, including issues, discussions and samples for the serverless container platform",
            ),
            (
                "Azure Cosmos DB emulator",
                "Azure/azure-cosmos-db-emulator-docker",
                "A Docker image for the Azure Cosmos DB emulator, so you can develop and test against a local Cosmos DB endpoint",
            ),
            (
                "Azure Functions .NET isolated worker",
                "Azure/azure-functions-dotnet-worker",
                "The isolated-process worker model for running Azure Functions in .NET, out-of-process from the Functions host",
            ),
            (
                "Azure Functions Core Tools",
                "Azure/azure-functions-core-tools",
                "Command-line tools for developing, testing and deploying Azure Functions on your own machine, including a local runtime and helpers for creating function apps",
            ),
            (
                "Azure Functions Durable Extension",
                "Azure/azure-functions-durable-extension",
                "The Durable Functions extension for Azure Functions, which adds stateful orchestration and entity functions on top of the Functions host",
            ),
            (
                "Azure Functions host",
                "Azure/azure-functions-host",
                "The Azure Functions runtime host that loads and runs function apps, used both in Azure and by the local Core Tools",
            ),
            (
                "Azure Functions Python worker",
                "Azure/azure-functions-python-worker",
                "The Python language worker for Azure Functions, which lets the Functions host run Python function apps",
            ),
            (
                "Azure Functions templates",
                "Azure/azure-functions-templates",
                "Official templates used by Azure Functions tooling to scaffold new functions in supported languages",
            ),
            (
                "Azurite",
                "Azure/Azurite",
                "An open-source local emulator for Azure Storage, including the Blob, Queue and Table services, for development and testing",
            ),
        ],
    ),
    (
        "AKS and cloud-native tools",
        None,
        [
            (
                "AKS",
                "Azure/AKS",
                "The public repository for Azure Kubernetes Service, including issues, feature requests, release notes and guidance for running Kubernetes on Azure",
            ),
            (
                "AKS Engine",
                "Azure/aks-engine",
                "A legacy command-line tool for provisioning Kubernetes clusters on Azure, now superseded by AKS and Cluster API Provider Azure. This repository is archived. This snapshot last saw a push on 2023-10-24",
            ),
            (
                "Application Gateway Ingress Controller",
                "Azure/application-gateway-kubernetes-ingress",
                "An ingress controller that configures Azure Application Gateway for Kubernetes clusters, including AKS",
            ),
            (
                "Azure Workload Identity",
                "Azure/azure-workload-identity",
                "A project that integrates Kubernetes workload identity with Microsoft Entra Workload ID, so pods can authenticate to Azure without stored secrets",
            ),
            (
                "Cluster API Provider Azure",
                "kubernetes-sigs/cluster-api-provider-azure",
                "A Cluster API provider for declarative, Kubernetes-style management of Kubernetes clusters on Azure",
            ),
            (
                "Dapr",
                "dapr/dapr",
                "A portable, event-driven runtime for building distributed applications, commonly used on Kubernetes including AKS, and not Azure-only",
            ),
            (
                "Draft",
                "Azure/draft",
                "A tool that scaffolds the files needed to run an application on Kubernetes, including Dockerfiles, Kubernetes manifests and GitHub Actions workflows",
            ),
            (
                "Karpenter Provider Azure",
                "Azure/karpenter-provider-azure",
                "The Azure provider for Karpenter, which automatically provisions and scales AKS node compute in response to unschedulable pods",
            ),
            (
                "KEDA",
                "kedacore/keda",
                "Kubernetes Event-driven Autoscaling, a component that scales workloads based on event sources, commonly used on AKS and not Azure-only",
            ),
            (
                "kubelogin",
                "Azure/kubelogin",
                "A client-go credential plugin that authenticates to Kubernetes clusters using Microsoft Entra ID, including AKS clusters",
            ),
            (
                "Radius",
                "radius-project/radius",
                "An open-source, cloud-native application platform for deploying and managing applications across clouds and Kubernetes clusters, including Azure, and not Azure-only",
            ),
            (
                "Retina",
                "microsoft/retina",
                "A Kubernetes-native observability platform for container networking, used to collect and inspect network telemetry in clusters including AKS",
            ),
        ],
    ),
    (
        "Azure AI samples",
        None,
        [
            (
                "Azure AI Travel Agents",
                "Azure-Samples/azure-ai-travel-agents",
                "A sample that shows how to build a travel-agent application with Azure AI services, including multi-agent patterns",
            ),
            (
                "Azure Machine Learning examples",
                "Azure/azureml-examples",
                "Official examples and notebooks for Azure Machine Learning, covering training, evaluation, deployment and MLOps scenarios",
            ),
            (
                "Azure Search OpenAI demo",
                "Azure-Samples/azure-search-openai-demo",
                "A sample chat application that uses Azure OpenAI and Azure AI Search to answer questions over your own data, often called the ChatGPT + Enterprise data pattern",
            ),
            (
                "Get started with AI agents",
                "Azure-Samples/get-started-with-ai-agents",
                "A getting-started sample for building AI agents with Azure AI Foundry and related Azure AI services",
            ),
            (
                "Get started with AI chat",
                "Azure-Samples/get-started-with-ai-chat",
                "A getting-started sample for building an AI chat application with Azure AI Foundry and related Azure AI services",
            ),
            (
                "Prompt flow",
                "microsoft/promptflow",
                "A development tool for building, evaluating and deploying LLM applications as flows, with integrations for Azure AI and Azure Machine Learning",
            ),
        ],
    ),
    (
        "Cost, governance and learning",
        None,
        [
            (
                "Azure Docs",
                "MicrosoftDocs/azure-docs",
                "The source for official Azure product documentation published on Microsoft Learn. The licence file is CC-BY-4.0",
            ),
            (
                "Azure Policy",
                "Azure/azure-policy",
                "Official Azure Policy built-in initiative and policy definitions, plus samples for writing and assigning policies that govern Azure resources",
            ),
            (
                "Azure Review Checklists",
                "Azure/review-checklists",
                "Checklists for reviewing Azure architectures and workloads against Azure guidance, including the Well-Architected Framework",
            ),
            (
                "Cloud Adoption Framework",
                "MicrosoftDocs/cloud-adoption-framework",
                "The source for the official Microsoft Cloud Adoption Framework for Azure documentation, covering strategy, planning, landing zones and governance. The licence file is CC-BY-4.0",
            ),
            (
                "FinOps toolkit",
                "microsoft/finops-toolkit",
                "A collection of tools, workbooks and automation for FinOps on Azure, including cost reporting and optimisation helpers",
            ),
            (
                "Well-Architected Tools",
                "Azure/WellArchitected-Tools",
                "Tools and assessments that support the Azure Well-Architected Framework, including workload reviews and related guidance",
            ),
        ],
    ),
    (
        "Security posture and identity",
        None,
        [
            (
                "Azure Hound",
                "SpecterOps/AzureHound",
                "A BloodHound data collector for Microsoft Azure and Entra ID, used to map relationships and attack paths in a tenant. Authorized testing only: use it only on subscriptions and tenants you are authorised to test",
            ),
            (
                "Azure Network Security",
                "Azure/Azure-Network-Security",
                "A collection of Azure network-security resources, including samples, scripts and guidance for securing Azure networking",
            ),
            (
                "MicroBurst",
                "NetSPI/MicroBurst",
                "A collection of PowerShell scripts for assessing Microsoft Azure security, including service discovery, audit and post-exploitation helpers. Authorized testing only: use it only on subscriptions you are authorised to test. This snapshot last saw a push on 2026-06-29",
            ),
            (
                "Microsoft Authentication Library for .NET",
                "AzureAD/microsoft-authentication-library-for-dotnet",
                "The Microsoft Authentication Library (MSAL) for .NET, used to acquire tokens from Microsoft Entra ID in .NET applications",
            ),
            (
                "Microsoft Authentication Library for JavaScript",
                "AzureAD/microsoft-authentication-library-for-js",
                "The Microsoft Authentication Library (MSAL) for JavaScript, used to acquire tokens from Microsoft Entra ID in browser and Node.js applications",
            ),
            (
                "Microsoft Authentication Library for Python",
                "AzureAD/microsoft-authentication-library-for-python",
                "The Microsoft Authentication Library (MSAL) for Python, used to acquire tokens from Microsoft Entra ID in Python applications. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "Microsoft Identity Web",
                "AzureAD/microsoft-identity-web",
                "An ASP.NET Core library that wraps MSAL.NET and simplifies signing in users and calling APIs protected by Microsoft Entra ID",
            ),
            (
                "Microsoft Sentinel",
                "Azure/Azure-Sentinel",
                "The official repository for Microsoft Sentinel (Azure Sentinel) content, including detection queries, hunting queries, workbooks, playbooks and data connectors",
            ),
            (
                "MSTICPy",
                "microsoft/msticpy",
                "A Python library of security-investigation and threat-intelligence tools from Microsoft Threat Intelligence, used in notebooks and with Microsoft Sentinel. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "PowerZure",
                "hausec/PowerZure",
                "A PowerShell framework for assessing and attacking Azure and Entra ID after you already have access. Authorized testing only: use it only on subscriptions and tenants you are authorised to test. This snapshot last saw a push on 2025-10-18",
            ),
            (
                "Stormspotter",
                "Azure/Stormspotter",
                "An Azure Red Team tool that creates a graph of Azure and Entra objects and relationships for security review. Authorized testing only: use it only on subscriptions and tenants you are authorised to test. This snapshot last saw a push on 2022-07-20",
            ),
        ],
    ),
]

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)


def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
