<div align="center">

# Awesome Craft Azure [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.

<img src="assets/craft-azure.svg" alt="Pixel-art night workshop with a resource rack, a template bench and a container grid, labelled CRAFT AZURE" width="100%">

![Tools](https://img.shields.io/badge/tools-72-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-193.0k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Azure?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Azure/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Azure?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Azure/commits/main)

</div>

Azure is a proprietary cloud, and most of the tools here need a paid Azure subscription to deploy or manage resources. This list covers open-source tooling: official SDKs and CLIs, Bicep and other infrastructure-as-code projects, Functions and Container Apps tooling, local emulators, AKS and portable cloud-native tools, Azure AI samples, cost and governance, and security posture projects. Semantic Kernel is listed in Awesome Craft Copilot. Prowler, which also covers Azure, is listed in Awesome Craft Cybersecurity. Offensive tools that target Azure subscriptions are flagged as authorized testing only. Phishing kits and token-theft tools aimed at other people's subscriptions are not listed. Every GitHub entry below was checked on 2026-11-20.

## Contents

- [Dashboard](#dashboard)
- [SDKs and CLIs](#sdks-and-clis)
- [Infrastructure as code](#infrastructure-as-code)
- [Functions, Container Apps and emulators](#functions-container-apps-and-emulators)
- [AKS and cloud-native tools](#aks-and-cloud-native-tools)
- [Azure AI samples](#azure-ai-samples)
- [Cost, governance and learning](#cost-governance-and-learning)
- [Security posture and identity](#security-posture-and-identity)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">72</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">193.0k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">107.0k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">57/72</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">15</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-20. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-20. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-20. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">193.0k</span>) and combined forks (<span class="ev-est">107.0k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (72 of 72 entries for stars, 72 of 72 for forks).
- Pushed in the last 30 days (<span class="ev-est">57/72</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-21. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Dapr</b></td><td>AKS and cloud-native tools</td><td align="right"><span class="ev-fact">26.2k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Azure Quickstart Templates</b></td><td>Infrastructure as code</td><td align="right"><span class="ev-fact">14.9k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Prompt flow</b></td><td>Azure AI samples</td><td align="right"><span class="ev-fact">11.3k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">4</td><td><b>Azure Docs</b></td><td>Cost, governance and learning</td><td align="right"><span class="ev-fact">11.0k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">5</td><td><b>KEDA</b></td><td>AKS and cloud-native tools</td><td align="right"><span class="ev-fact">10.7k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">6</td><td><b>Azure Search OpenAI demo</b></td><td>Azure AI samples</td><td align="right"><span class="ev-fact">7.8k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">7</td><td><b>Microsoft Sentinel</b></td><td>Security posture and identity</td><td align="right"><span class="ev-fact">6.3k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">8</td><td><b>Azure SDK for .NET</b></td><td>SDKs and CLIs</td><td align="right"><span class="ev-fact">6.1k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">9</td><td><b>TypeSpec</b></td><td>SDKs and CLIs</td><td align="right"><span class="ev-fact">5.9k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">10</td><td><b>Azure SDK for Python</b></td><td>SDKs and CLIs</td><td align="right"><span class="ev-fact">5.6k</span></td><td><code>████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "SDKs and CLIs" : 44140
    "Infrastructure as code" : 31607
    "Functions, Container Apps and emulators" : 8428
    "AKS and cloud-native tools" : 48147
    "Azure AI samples" : 22266
    "Cost, governance and learning" : 15257
    "Security posture and identity" : 23164
```

### Licences

![MIT](https://img.shields.io/badge/MIT-54-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-6-64748b?style=flat-square) ![MPL-2.0](https://img.shields.io/badge/MPL--2.0-4-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-3-64748b?style=flat-square) ![CC-BY-4.0](https://img.shields.io/badge/CC--BY--4.0-2-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-2-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with an Azure subscription. Mixed-licence repositories, non-OSI licences and tools that need a paid subscription are flagged in the entry text.

## SDKs and CLIs

The Azure SDKs and CLIs talk to Azure Resource Manager and other Azure APIs, which need an Azure subscription and credentials. Bicep is listed under Infrastructure as code.

- [AutoRest](https://github.com/Azure/autorest) - An OpenAPI specification code generator that supports C#, PowerShell, Go, Java, Node.js, TypeScript and Python. The README states that AutoRest is deprecated and will be retired on 1 July 2026. ![Stars](https://img.shields.io/github/stars/Azure/autorest?style=flat-square&label=%E2%AD%90)
- [AzCopy](https://github.com/Azure/azure-storage-azcopy) - A command-line utility for copying blobs or files to and from Azure Storage, and between storage accounts. ![Stars](https://img.shields.io/github/stars/Azure/azure-storage-azcopy?style=flat-square&label=%E2%AD%90)
- [Azure CLI](https://github.com/Azure/azure-cli) - The official command-line interface for managing Azure resources, installable on Windows, macOS and Linux, and also available as a Docker image. ![Stars](https://img.shields.io/github/stars/Azure/azure-cli?style=flat-square&label=%E2%AD%90)
- [Azure Developer CLI](https://github.com/Azure/azure-dev) - A developer command-line tool (azd) that provides a set of commands for deploying applications to Azure using a repeatable, template-driven workflow. ![Stars](https://img.shields.io/github/stars/Azure/azure-dev?style=flat-square&label=%E2%AD%90)
- [Azure PowerShell](https://github.com/Azure/azure-powershell) - A set of PowerShell cmdlets for managing Azure resources from PowerShell. GitHub reports no standard SPDX licence; the licence file contains the Apache License 2.0. ![Stars](https://img.shields.io/github/stars/Azure/azure-powershell?style=flat-square&label=%E2%AD%90)
- [Azure REST API specs](https://github.com/Azure/azure-rest-api-specs) - The source of truth for REST API specifications of Azure services, used to generate official Azure SDKs and documentation. ![Stars](https://img.shields.io/github/stars/Azure/azure-rest-api-specs?style=flat-square&label=%E2%AD%90)
- [Azure SDK for .NET](https://github.com/Azure/azure-sdk-for-net) - The official Azure SDK for .NET, a collection of libraries for calling Azure services from .NET applications. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-net?style=flat-square&label=%E2%AD%90)
- [Azure SDK for C++](https://github.com/Azure/azure-sdk-for-cpp) - The official Azure SDK for C++, a collection of libraries for calling Azure services from C++ applications. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-cpp?style=flat-square&label=%E2%AD%90)
- [Azure SDK for Go](https://github.com/Azure/azure-sdk-for-go) - The official Azure SDK for Go, a collection of libraries for calling Azure services from Go applications. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-go?style=flat-square&label=%E2%AD%90)
- [Azure SDK for Java](https://github.com/Azure/azure-sdk-for-java) - The official Azure SDK for Java, a collection of libraries for calling Azure services from Java applications. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-java?style=flat-square&label=%E2%AD%90)
- [Azure SDK for JavaScript](https://github.com/Azure/azure-sdk-for-js) - The official Azure SDK for JavaScript and TypeScript, a collection of libraries for calling Azure services from Node.js and the browser. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-js?style=flat-square&label=%E2%AD%90)
- [Azure SDK for Python](https://github.com/Azure/azure-sdk-for-python) - The official Azure SDK for Python, a collection of libraries for calling Azure services from Python applications. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-python?style=flat-square&label=%E2%AD%90)
- [Azure SDK for Rust](https://github.com/Azure/azure-sdk-for-rust) - The official Azure SDK for Rust, a collection of libraries for calling Azure services from Rust applications. ![Stars](https://img.shields.io/github/stars/Azure/azure-sdk-for-rust?style=flat-square&label=%E2%AD%90)
- [TypeSpec](https://github.com/microsoft/typespec) - A language and compiler for describing APIs, used by Azure to define service APIs and generate client SDKs and OpenAPI descriptions. ![Stars](https://img.shields.io/github/stars/microsoft/typespec?style=flat-square&label=%E2%AD%90)

## Infrastructure as code

Azure Verified Modules (AVM) are the current official module standard for Bicep and Terraform on Azure. The Azure Landing Zones Bicep modules are the classic Bicep implementation of that architecture.

- [AzTfExport](https://github.com/Azure/aztfexport) - A tool that exports existing Azure resources to Terraform configuration and state, using the AzureRM and AzAPI providers. ![Stars](https://img.shields.io/github/stars/Azure/aztfexport?style=flat-square&label=%E2%AD%90)
- [Azure Landing Zones Bicep](https://github.com/Azure/alz-bicep) - Bicep (Classic) modules that deploy the Azure Landing Zones conceptual architecture in a modular way. The README describes this as the classic Bicep implementation. ![Stars](https://img.shields.io/github/stars/Azure/alz-bicep?style=flat-square&label=%E2%AD%90)
- [Azure Landing Zones Enterprise-Scale](https://github.com/Azure/Enterprise-Scale) - The Azure Landing Zones (Enterprise-Scale) architecture, with prescriptive guidance, Azure best practices and design principles for defining an Azure architecture. ![Stars](https://img.shields.io/github/stars/Azure/Enterprise-Scale?style=flat-square&label=%E2%AD%90)
- [Azure Quickstart Templates](https://github.com/Azure/azure-quickstart-templates) - A collection of Azure Resource Manager templates contributed by the community, covering common Azure deployment scenarios. ![Stars](https://img.shields.io/github/stars/Azure/azure-quickstart-templates?style=flat-square&label=%E2%AD%90)
- [Azure Resource Manager Template Toolkit](https://github.com/Azure/arm-ttk) - A toolkit for analysing and testing Azure Resource Manager templates against coding best practices. ![Stars](https://img.shields.io/github/stars/Azure/arm-ttk?style=flat-square&label=%E2%AD%90)
- [Azure Verified Modules](https://github.com/Azure/Azure-Verified-Modules) - The landing repository for Azure Verified Modules, the official, supported module standard for deploying Azure resources with Bicep and Terraform. ![Stars](https://img.shields.io/github/stars/Azure/Azure-Verified-Modules?style=flat-square&label=%E2%AD%90)
- [Bicep](https://github.com/Azure/bicep) - A domain-specific language and compiler for deploying Azure resources, designed as a more readable alternative to Azure Resource Manager JSON templates. ![Stars](https://img.shields.io/github/stars/Azure/bicep?style=flat-square&label=%E2%AD%90)
- [Bicep registry modules](https://github.com/Azure/bicep-registry-modules) - Bicep modules published to the public Bicep Registry, including Azure Verified Modules for Bicep. ![Stars](https://img.shields.io/github/stars/Azure/bicep-registry-modules?style=flat-square&label=%E2%AD%90)
- [PSRule for Azure](https://github.com/Azure/PSRule.Rules.Azure) - A set of PSRule rules that check Azure Infrastructure as Code, including Bicep and ARM templates, against the Azure Well-Architected Framework and Azure landing-zone guidance. ![Stars](https://img.shields.io/github/stars/Azure/PSRule.Rules.Azure?style=flat-square&label=%E2%AD%90)
- [Pulumi Azure Native](https://github.com/pulumi/pulumi-azure-native) - The Pulumi Azure Native provider, which exposes Azure Resource Manager APIs as Pulumi resources, generated from the Azure REST API specifications. ![Stars](https://img.shields.io/github/stars/pulumi/pulumi-azure-native?style=flat-square&label=%E2%AD%90)
- [Template Analyzer](https://github.com/Azure/template-analyzer) - A scanner that checks Azure Resource Manager and Bicep templates for security misconfiguration and best-practice issues before deployment. ![Stars](https://img.shields.io/github/stars/Azure/template-analyzer?style=flat-square&label=%E2%AD%90)
- [Terraform Provider AzAPI](https://github.com/Azure/terraform-provider-azapi) - A Terraform provider that talks to Azure Resource Manager APIs directly, covering services and features that may not yet be in the AzureRM provider. ![Stars](https://img.shields.io/github/stars/Azure/terraform-provider-azapi?style=flat-square&label=%E2%AD%90)
- [Terraform Provider AzureAD](https://github.com/hashicorp/terraform-provider-azuread) - The official Terraform provider for Microsoft Entra ID (Azure AD), used to manage users, groups, applications and related directory resources. ![Stars](https://img.shields.io/github/stars/hashicorp/terraform-provider-azuread?style=flat-square&label=%E2%AD%90)
- [Terraform Provider AzureRM](https://github.com/hashicorp/terraform-provider-azurerm) - The official Terraform provider for Azure Resource Manager, used to manage Azure infrastructure as code. ![Stars](https://img.shields.io/github/stars/hashicorp/terraform-provider-azurerm?style=flat-square&label=%E2%AD%90)

## Functions, Container Apps and emulators

Azurite emulates Azure Storage locally. The Cosmos DB emulator image is for local development and is not the production service. These tools still target Azure APIs and, once you deploy, a subscription.

- [Azure Container Apps](https://github.com/microsoft/azure-container-apps) - The public repository for Azure Container Apps, including issues, discussions and samples for the serverless container platform. ![Stars](https://img.shields.io/github/stars/microsoft/azure-container-apps?style=flat-square&label=%E2%AD%90)
- [Azure Cosmos DB emulator](https://github.com/Azure/azure-cosmos-db-emulator-docker) - A Docker image for the Azure Cosmos DB emulator, so you can develop and test against a local Cosmos DB endpoint. ![Stars](https://img.shields.io/github/stars/Azure/azure-cosmos-db-emulator-docker?style=flat-square&label=%E2%AD%90)
- [Azure Functions .NET isolated worker](https://github.com/Azure/azure-functions-dotnet-worker) - The isolated-process worker model for running Azure Functions in .NET, out-of-process from the Functions host. ![Stars](https://img.shields.io/github/stars/Azure/azure-functions-dotnet-worker?style=flat-square&label=%E2%AD%90)
- [Azure Functions Core Tools](https://github.com/Azure/azure-functions-core-tools) - Command-line tools for developing, testing and deploying Azure Functions on your own machine, including a local runtime and helpers for creating function apps. ![Stars](https://img.shields.io/github/stars/Azure/azure-functions-core-tools?style=flat-square&label=%E2%AD%90)
- [Azure Functions Durable Extension](https://github.com/Azure/azure-functions-durable-extension) - The Durable Functions extension for Azure Functions, which adds stateful orchestration and entity functions on top of the Functions host. ![Stars](https://img.shields.io/github/stars/Azure/azure-functions-durable-extension?style=flat-square&label=%E2%AD%90)
- [Azure Functions host](https://github.com/Azure/azure-functions-host) - The Azure Functions runtime host that loads and runs function apps, used both in Azure and by the local Core Tools. ![Stars](https://img.shields.io/github/stars/Azure/azure-functions-host?style=flat-square&label=%E2%AD%90)
- [Azure Functions Python worker](https://github.com/Azure/azure-functions-python-worker) - The Python language worker for Azure Functions, which lets the Functions host run Python function apps. ![Stars](https://img.shields.io/github/stars/Azure/azure-functions-python-worker?style=flat-square&label=%E2%AD%90)
- [Azure Functions templates](https://github.com/Azure/azure-functions-templates) - Official templates used by Azure Functions tooling to scaffold new functions in supported languages. ![Stars](https://img.shields.io/github/stars/Azure/azure-functions-templates?style=flat-square&label=%E2%AD%90)
- [Azurite](https://github.com/Azure/Azurite) - An open-source local emulator for Azure Storage, including the Blob, Queue and Table services, for development and testing. ![Stars](https://img.shields.io/github/stars/Azure/Azurite?style=flat-square&label=%E2%AD%90)

## AKS and cloud-native tools

AKS Engine is archived; Cluster API Provider Azure and the official AKS repository are the current starting points. KEDA, Dapr and Radius are portable projects that are commonly used on AKS, not Azure-only.

- [AKS](https://github.com/Azure/AKS) - The public repository for Azure Kubernetes Service, including issues, feature requests, release notes and guidance for running Kubernetes on Azure. ![Stars](https://img.shields.io/github/stars/Azure/AKS?style=flat-square&label=%E2%AD%90)
- [AKS Engine](https://github.com/Azure/aks-engine) - A legacy command-line tool for provisioning Kubernetes clusters on Azure, now superseded by AKS and Cluster API Provider Azure. This repository is archived. This snapshot last saw a push on 2023-10-24. ![Stars](https://img.shields.io/github/stars/Azure/aks-engine?style=flat-square&label=%E2%AD%90)
- [Application Gateway Ingress Controller](https://github.com/Azure/application-gateway-kubernetes-ingress) - An ingress controller that configures Azure Application Gateway for Kubernetes clusters, including AKS. ![Stars](https://img.shields.io/github/stars/Azure/application-gateway-kubernetes-ingress?style=flat-square&label=%E2%AD%90)
- [Azure Workload Identity](https://github.com/Azure/azure-workload-identity) - A project that integrates Kubernetes workload identity with Microsoft Entra Workload ID, so pods can authenticate to Azure without stored secrets. ![Stars](https://img.shields.io/github/stars/Azure/azure-workload-identity?style=flat-square&label=%E2%AD%90)
- [Cluster API Provider Azure](https://github.com/kubernetes-sigs/cluster-api-provider-azure) - A Cluster API provider for declarative, Kubernetes-style management of Kubernetes clusters on Azure. ![Stars](https://img.shields.io/github/stars/kubernetes-sigs/cluster-api-provider-azure?style=flat-square&label=%E2%AD%90)
- [Dapr](https://github.com/dapr/dapr) - A portable, event-driven runtime for building distributed applications, commonly used on Kubernetes including AKS, and not Azure-only. ![Stars](https://img.shields.io/github/stars/dapr/dapr?style=flat-square&label=%E2%AD%90)
- [Draft](https://github.com/Azure/draft) - A tool that scaffolds the files needed to run an application on Kubernetes, including Dockerfiles, Kubernetes manifests and GitHub Actions workflows. ![Stars](https://img.shields.io/github/stars/Azure/draft?style=flat-square&label=%E2%AD%90)
- [Karpenter Provider Azure](https://github.com/Azure/karpenter-provider-azure) - The Azure provider for Karpenter, which automatically provisions and scales AKS node compute in response to unschedulable pods. ![Stars](https://img.shields.io/github/stars/Azure/karpenter-provider-azure?style=flat-square&label=%E2%AD%90)
- [KEDA](https://github.com/kedacore/keda) - Kubernetes Event-driven Autoscaling, a component that scales workloads based on event sources, commonly used on AKS and not Azure-only. ![Stars](https://img.shields.io/github/stars/kedacore/keda?style=flat-square&label=%E2%AD%90)
- [kubelogin](https://github.com/Azure/kubelogin) - A client-go credential plugin that authenticates to Kubernetes clusters using Microsoft Entra ID, including AKS clusters. ![Stars](https://img.shields.io/github/stars/Azure/kubelogin?style=flat-square&label=%E2%AD%90)
- [Radius](https://github.com/radius-project/radius) - An open-source, cloud-native application platform for deploying and managing applications across clouds and Kubernetes clusters, including Azure, and not Azure-only. ![Stars](https://img.shields.io/github/stars/radius-project/radius?style=flat-square&label=%E2%AD%90)
- [Retina](https://github.com/microsoft/retina) - A Kubernetes-native observability platform for container networking, used to collect and inspect network telemetry in clusters including AKS. ![Stars](https://img.shields.io/github/stars/microsoft/retina?style=flat-square&label=%E2%AD%90)

## Azure AI samples

These samples use Azure OpenAI, Azure AI Foundry or related Azure AI services, which are commercial and need a subscription. Semantic Kernel is listed in Awesome Craft Copilot.

- [Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents) - A sample that shows how to build a travel-agent application with Azure AI services, including multi-agent patterns. ![Stars](https://img.shields.io/github/stars/Azure-Samples/azure-ai-travel-agents?style=flat-square&label=%E2%AD%90)
- [Azure Machine Learning examples](https://github.com/Azure/azureml-examples) - Official examples and notebooks for Azure Machine Learning, covering training, evaluation, deployment and MLOps scenarios. ![Stars](https://img.shields.io/github/stars/Azure/azureml-examples?style=flat-square&label=%E2%AD%90)
- [Azure Search OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) - A sample chat application that uses Azure OpenAI and Azure AI Search to answer questions over your own data, often called the ChatGPT + Enterprise data pattern. ![Stars](https://img.shields.io/github/stars/Azure-Samples/azure-search-openai-demo?style=flat-square&label=%E2%AD%90)
- [Get started with AI agents](https://github.com/Azure-Samples/get-started-with-ai-agents) - A getting-started sample for building AI agents with Azure AI Foundry and related Azure AI services. ![Stars](https://img.shields.io/github/stars/Azure-Samples/get-started-with-ai-agents?style=flat-square&label=%E2%AD%90)
- [Get started with AI chat](https://github.com/Azure-Samples/get-started-with-ai-chat) - A getting-started sample for building an AI chat application with Azure AI Foundry and related Azure AI services. ![Stars](https://img.shields.io/github/stars/Azure-Samples/get-started-with-ai-chat?style=flat-square&label=%E2%AD%90)
- [Prompt flow](https://github.com/microsoft/promptflow) - A development tool for building, evaluating and deploying LLM applications as flows, with integrations for Azure AI and Azure Machine Learning. ![Stars](https://img.shields.io/github/stars/microsoft/promptflow?style=flat-square&label=%E2%AD%90)

## Cost, governance and learning

The Cloud Adoption Framework and Azure landing-zone repositories are guidance and templates, not a hosted service.

- [Azure Docs](https://github.com/MicrosoftDocs/azure-docs) - The source for official Azure product documentation published on Microsoft Learn. The licence file is CC-BY-4.0. ![Stars](https://img.shields.io/github/stars/MicrosoftDocs/azure-docs?style=flat-square&label=%E2%AD%90)
- [Azure Policy](https://github.com/Azure/azure-policy) - Official Azure Policy built-in initiative and policy definitions, plus samples for writing and assigning policies that govern Azure resources. ![Stars](https://img.shields.io/github/stars/Azure/azure-policy?style=flat-square&label=%E2%AD%90)
- [Azure Review Checklists](https://github.com/Azure/review-checklists) - Checklists for reviewing Azure architectures and workloads against Azure guidance, including the Well-Architected Framework. ![Stars](https://img.shields.io/github/stars/Azure/review-checklists?style=flat-square&label=%E2%AD%90)
- [Cloud Adoption Framework](https://github.com/MicrosoftDocs/cloud-adoption-framework) - The source for the official Microsoft Cloud Adoption Framework for Azure documentation, covering strategy, planning, landing zones and governance. The licence file is CC-BY-4.0. ![Stars](https://img.shields.io/github/stars/MicrosoftDocs/cloud-adoption-framework?style=flat-square&label=%E2%AD%90)
- [FinOps toolkit](https://github.com/microsoft/finops-toolkit) - A collection of tools, workbooks and automation for FinOps on Azure, including cost reporting and optimisation helpers. ![Stars](https://img.shields.io/github/stars/microsoft/finops-toolkit?style=flat-square&label=%E2%AD%90)
- [Well-Architected Tools](https://github.com/Azure/WellArchitected-Tools) - Tools and assessments that support the Azure Well-Architected Framework, including workload reviews and related guidance. ![Stars](https://img.shields.io/github/stars/Azure/WellArchitected-Tools?style=flat-square&label=%E2%AD%90)

## Security posture and identity

Prowler also covers Azure and is listed in Awesome Craft Cybersecurity. Offensive tools are flagged as authorized testing only.

- [Azure Hound](https://github.com/SpecterOps/AzureHound) - A BloodHound data collector for Microsoft Azure and Entra ID, used to map relationships and attack paths in a tenant. Authorized testing only: use it only on subscriptions and tenants you are authorised to test. ![Stars](https://img.shields.io/github/stars/SpecterOps/AzureHound?style=flat-square&label=%E2%AD%90)
- [Azure Network Security](https://github.com/Azure/Azure-Network-Security) - A collection of Azure network-security resources, including samples, scripts and guidance for securing Azure networking. ![Stars](https://img.shields.io/github/stars/Azure/Azure-Network-Security?style=flat-square&label=%E2%AD%90)
- [MicroBurst](https://github.com/NetSPI/MicroBurst) - A collection of PowerShell scripts for assessing Microsoft Azure security, including service discovery, audit and post-exploitation helpers. Authorized testing only: use it only on subscriptions you are authorised to test. This snapshot last saw a push on 2026-06-29. ![Stars](https://img.shields.io/github/stars/NetSPI/MicroBurst?style=flat-square&label=%E2%AD%90)
- [Microsoft Authentication Library for .NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) - The Microsoft Authentication Library (MSAL) for .NET, used to acquire tokens from Microsoft Entra ID in .NET applications. ![Stars](https://img.shields.io/github/stars/AzureAD/microsoft-authentication-library-for-dotnet?style=flat-square&label=%E2%AD%90)
- [Microsoft Authentication Library for JavaScript](https://github.com/AzureAD/microsoft-authentication-library-for-js) - The Microsoft Authentication Library (MSAL) for JavaScript, used to acquire tokens from Microsoft Entra ID in browser and Node.js applications. ![Stars](https://img.shields.io/github/stars/AzureAD/microsoft-authentication-library-for-js?style=flat-square&label=%E2%AD%90)
- [Microsoft Authentication Library for Python](https://github.com/AzureAD/microsoft-authentication-library-for-python) - The Microsoft Authentication Library (MSAL) for Python, used to acquire tokens from Microsoft Entra ID in Python applications. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/AzureAD/microsoft-authentication-library-for-python?style=flat-square&label=%E2%AD%90)
- [Microsoft Identity Web](https://github.com/AzureAD/microsoft-identity-web) - An ASP.NET Core library that wraps MSAL.NET and simplifies signing in users and calling APIs protected by Microsoft Entra ID. ![Stars](https://img.shields.io/github/stars/AzureAD/microsoft-identity-web?style=flat-square&label=%E2%AD%90)
- [Microsoft Sentinel](https://github.com/Azure/Azure-Sentinel) - The official repository for Microsoft Sentinel (Azure Sentinel) content, including detection queries, hunting queries, workbooks, playbooks and data connectors. ![Stars](https://img.shields.io/github/stars/Azure/Azure-Sentinel?style=flat-square&label=%E2%AD%90)
- [MSTICPy](https://github.com/microsoft/msticpy) - A Python library of security-investigation and threat-intelligence tools from Microsoft Threat Intelligence, used in notebooks and with Microsoft Sentinel. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/microsoft/msticpy?style=flat-square&label=%E2%AD%90)
- [PowerZure](https://github.com/hausec/PowerZure) - A PowerShell framework for assessing and attacking Azure and Entra ID after you already have access. Authorized testing only: use it only on subscriptions and tenants you are authorised to test. This snapshot last saw a push on 2025-10-18. Stale: last push 2025-10-18, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/hausec/PowerZure?style=flat-square&label=%E2%AD%90)
- [Stormspotter](https://github.com/Azure/Stormspotter) - An Azure Red Team tool that creates a graph of Azure and Entra objects and relationships for security review. Authorized testing only: use it only on subscriptions and tenants you are authorised to test. This snapshot last saw a push on 2022-07-20. Stale: last push 2024-01-08, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Azure/Stormspotter?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Azure&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Azure&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
