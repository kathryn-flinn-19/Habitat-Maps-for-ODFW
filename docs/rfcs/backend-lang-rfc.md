**<u>RFC: Backend Language</u>** Author: Julia Feldhousen Date: 10/25/2026 Status: Accepted Decision Date: 11/23/2026 Deciders: Habitat Maps for ODFW team 

# **1. Problem and Context** 

Our project, Habitat Maps for ODFW is a software engineering capstone project at Oregon State University in collaboration with Oregon Department of Fish and Wildlife. ODFW is responsible for managing over 800 species and displays habitat range maps for these species as developed by the USGS through its GAP Analysis Project [1, 6]. However, these maps do not always reflect the current knowledge of wildlife experts at ODFW. Unfortunately, experts do not currently have an easy way of modifying and adjusting these maps based on their own knowledge of species and their habitats. 

The goal of our project is to develop an accessible tool that will allow experts at ODFW to modify and generate habitat and range maps by adjusting deductive rules and data layers as they see fit. Accessibility, especially the simplicity of installing, running, and using the application, is a primary requirement by our project partner, so a huge part of this RFC is how lightweight we can keep our final product [6]. 

Our team was provided a simple Python script that can load and display habitat maps for one species using only three of the ten available geospatial data layers [1, 8]. We were given flexibility in determining the stack, hosting, data management, and development process. Our project partner did note that the size and management of the geospatial datasets is going to be a significant challenge and consideration. 

The decision addressed in this RFC is what language to use for the backend of our application. The backend will be responsible for processing large geospatial datasets, applying speciesspecific habitat rules, generating habitat maps, and communicating with the frontend [6, 7]. This decision has to be made early in development because it will affect our software architecture, dependencies, and general implementation of future features. Without an explicit analysis of this decision, our team will likely keep using Python simply because the provided script was written in Python, without actually determining if it is the most appropriate language for the completed application. 

This decision is difficult to reverse because changing our backend language late in development means rewriting large portions of the codebase, replacing dependencies, modifying frontend integration, and then also confirming no regression occured. 

# **2. Options** 

# Option 1: Do Nothing 

- Description: Our first option is to keep using Python as the backend language. This just means continuing to expand the existing script into a more comprehensive backend that supports additional geospatial datasets, habitat modeling functionality, and communication with a frontend, all without changing the language and rewriting code. 

- - Benefits: 

   - Allows the team to reuse the existing code rather than rewrite it in another language [8]. 

   - Provides access to established geospatial libraries, including Rasterio, GeoPandas, and NumPy [2, 3]. 

   - Python offers generally readable code that future developers can maintain easily. 

- Costs and consequences: 

   - Pure python generally has slower execution speeds than some compiled languages. 

   - Processing super large datasets could require additional performance optimization and memory management. 

- When this option would be appropriate: 

   - Python would be appropriate if compatibility with existing code, geospatial library availability, and long-term maintainability outweigh potential performance disadvantages. 

Option 2: C++ 

- Description: The second option is to develop the backend using C++. This would mean we have to translate our existing Python script into C++, and then implement our geospatial processing functionality with a library such as GDAL [5]. 

- - Benefits: 

   - Provides greater control over memory allocation and resource management. 

   - Offers the potential for faster execution of computationally intensive operations. 

   - Provides access to some established geospatial libraries. 

   - Supports optimization of large-scale raster processing operations. 

- Costs and consequences: 

   - Requires rewriting the existing Python implementation. 

   - Introduces greater development complexity, particularly regarding memory management and compilation. 

   - May require additional development time to implement functionality already available through Python libraries. 

   - Could make future maintenance more difficult for researchers that are primarily familiar with Python in geospatial work. 

- When this option would be appropriate: 

   - C++ would be appropriate if performance testing actually demonstrated that Python could not meet the application’s computational requirements, and the benefits of switching languages justified the additional development and maintenance costs. 

# Option 3: JavaScript/TypeScript (Node.js) 

- Description: The third option is to develop our backend using Javascript or Typescript with Node.js runtime. This could allow the frontend and backend to use the same language family, assuming we also made this decision for the frontend. 

- - Benefits: 

   - Reduces the number of programming languages used in our application. 

   - Provides an established ecosystem for developing APIs and web applications. 

   - Typescript provides static type checking, which can improve maintainability. 

- Costs and consequences: 

   - Requires rewriting the existing Python script. 

   - Has a less comprehensive ecosystem for scientific computing and geospatial raster processing than Python. 

   - Again, may require additional dependencies or external processing services. 

- When this option would be appropriate: Javascript or Typescript would be appropriate if the backend primarily handled API requests, application logic, and data transfer, rather than the actual computationally intensive geospatial processing. 

# **3. Analysis** 

Performance: 

Performance is a real consideration for this project because we need to process large geospatial datasets and generate individualized maps, all which requires a non-insignificant amount of computing power. Although C++ generally offers greater control over computational performance and memory management, Python already provides libraries optimized for scientific computing. Libraries such as Rasterio and NumPy rely on compiled code [2] [3] for many computationally intensive operations. Therefore, rewriting the backend in C++ would not necessarily result in a significant performance improvement. 

Node.js is good for handling web requests. However, computationally expensive operations can block its event loop, which might reduce application responsiveness. Additional worker threads or processes would be necessary to address this limitation. 

# Complexity: 

The existing implementation, located in starter_script/script.py, provides a foundation [8] for developing the backend in Python. Continuing with Python would allow the team to expand and 

refactor existing functionality rather than recreate it. Switching to C++ would introduce additional complexity associated with compilation, memory management, and translating existing functionality. Node.js would also require rewriting the geospatial processing functionality and potentially maintaining a separate processing component. 

However, Python also introduces complexity through the installation and configuration of our geospatial dependencies. Our team has encountered difficulties configuring Conda environments and installing compatible geospatial libraries. This problem can be eased with well-defined instructions for our users. 

# Maintainability: 

The availability of established libraries and supporting development tools is an important consideration when selecting a programming language [4]. Python’s established scientific computing ecosystem and readable syntax makes it a good option for long-term maintainability. Libraries such as NumPy and Rasterio reduce the amount of custom code we have to develop and maintain. Python’s general widespread adoption in this kind of research makes it easy for future developers to understand, troubleshoot, and extend the application after the project concludes. 

C++ potentially requires more specialized programming knowledge from future developers. TypeScript does offer static type checking and consistency with a JavaScript-based frontend, but these benefits must be weighed against the additional effort required to support geospatial processing. Regardless of which language we select, documentation, modular design, and automated testing will be necessary for long-term maintainability. 

# Security: 

Python and Javascript provide automatic memory management, reducing exposure to certain memory-related vulnerabilities compared to C++. However, their reliance on third-party dependencies, including native libraries, introduces additional security consideration. Since the application will be run locally rather than on a publicly accessible server, exposure to external security threats is reduced. Overall, security is less big of a differentiating factor in our decision between different languages. 

# Cost: 

The primary costs associated with this decision are time, maintenance effort, and computational resources. Continuing with Python avoids the initial cost of rewriting existing functionality. Although C++ could potentially reduce computational resource consumption, these savings would need to justify the additional development effort. Node.js could simplify frontend and backend integration, but also might increase the complexity of geospatial processing. 

# Supporting Evidence 

The existing Python implementation and discussions with our project partner provide evidence that Python is completely capable of supporting our required habitat modelling functionality. However, it is true that the starter script supports only a subset of the required datasets and does not establish whether Python will meet the performance requirements of the fully completed application. Without comparative benchmarks using identical datasets, hardware, and habitat rules, it is difficult to determine which language would definitely provide the best performance for our completed application. So, our current analysis will prioritize compatibility, development efficiency, and maintainability while identifying computational performance as a smaller consideration. 

# **4. Recommendation and Verification Plan** 

# Recommended option: 

Based on this analysis of tradeoffs, I recommend continuing to use Python as our primary backend programming language. Python provides the most appropriate balance between performance, development complexity, maintainability, and compatibility with existing project resources. Continuing with Python allows  our team to build upon the provided script and utilizing established libraries specifically designed for geospatial processing. 

Although C++ offers potential performance advantages, there is currently insufficient evidence to justify rewriting the existing implementation. Similarly, JavaScript and Typescript offer advantages for web development but are just less suited to the scientific computer requirements of this project. 

# Implementation: 

Implementation of this recommendation into our development is relatively simple, as we will simply continue to progress in planning, designing, and coding. Future steps will include: 

- Refactoring the existing Python script into modular components with clearly defined responsibilities. 

- Expand support for the ten geospatial data sources as required by individual species’ habitat rules. 

- Establish a standardized Python environment with documented dependencies and installation instructions. 

- Develop an interface between the Python backend and the frontend. 

- Establish automated testing and continuous integration to identify regressions throughout development. 

# Verification Plan: 

The success of this decision can be evaluated against the general functional and nonfunctional requirements and success metrics established in our project requirements document: 

- Map generation accuracy: Automated tests will compare generated habitat maps against expected logical intersections of selected data layers. The acceptance criterion is zero incorrectly generated intersections across the test suite. 

- Map generation performance: Measure the time required to generate an initial habitat map and regenerate a map after modifying selected data layers. Both operations should take less than two seconds on a device connected to OSU’s wifi. 

- Map responsiveness: Verify that zooming and panning update the displayed map within one second, including any backend processing required to support these operations. 

- Deductive rules and exports: Verify that modified deductive rulesets retain their changes and original file formats after export, and that re-uploading modified rules produces the expected habitat map. The target success rate for map and ruleset exports is 100%. 

- Data requirements: Measure the total amount of data users must download to operate the application. The current target is less than 10GB. 

- Accessibility and reproducibility: Test users should be able to operate the application successfully without additional guidance beyond the instructions provided on the website. 

Failure Detection and Fallback Plan: 

Failure to meet these points means we need to investigate whether the actual issue is related to Python, our libraries, our application architecture, or our implementation. 

If performance requirements are truly not met, we can first investigate optimization strategies within our implementation. If those optimizations are insufficient, it is possible to put computationally intensive components in a compiled language like C++ while retaining Python as the primary backend language. This would allow the team to address performance limitations without rewriting the entire application. However, it is pretty logistically challenging. 

# **5. Constraints** 

External Data Sources: 

The primary constraint in the selection of a backend programming language is the application’s reliance on external geospatial data sources. The project requires support for ten different data layers identified in the USGS GAP habitat modeling technical report. These datasets represent various environmental characteristics, including elevation, land cover, hydrography, which are then used to determine suitable habitats for individual species. 

The selected backend language must support reading, processing, and combining these datasets. Additionally, the large size of these datasets introduces constraints on storage capacity, memory usage, and processing efficiency. Python provides established libraries, such as Rasterio and NumPy, that support these requirements. Selecting a language without comparable geospatial processing capabilities would require additional dependencies, custom implementations, or external processing components, increasing the difficulty and complexity of our project. 

Another consideration is the accessibility of the completed application. Requiring users to manually download excessively large datasets or configure complicated geospatial dependencies could create barriers for wildlife experts at ODFW. Therefore, the backend should support a standardized and well-documented process for obtaining, organizing, and accessing the required data. 

Licensing, Intellectual Property and Confidentiality: 

Currently, there are no known licensing, IP, or confidentiality restrictions that prevent our team from selecting any of the proposed backend languages. These considerations do not favor one backend language over another, as far as we are aware. 

# **6. Delegation** 

Our team has established an AI usage policy that limits the use of AI primarily to debugging and generalizable boilerplate code - AI is not responsible for making architectural decisions  [9] The final selection of a backend programming language, in addition to the general establishment of our project requirements and needs, remains completely decided by our team. These decisions need a deeper understanding of our project partners expectations, our own capabilities, and longterm goals for the capstone. 

# **7. Decision** 

Status: Accepted 

- Decision Date: 11/23/2026 

- Decision Chair: Julie Feldhousen 

Our team has decided to continue using Python as the primary backend programming language. This decision prioritizes compatibility with the existing script, established geospatial processing libraries, development efficiency, and long-term maintainability. The decision may be reconsidered if Python fails to meet our established performance requirements. 

# **8. References** 

External Sources: 

- [1] U.S. Geological Survey (USGS). GAP Habitat Modeling Technical Report. 2019. https://pubs.usgs.gov/sir/2019/5034/sir20195034.pdf 

- [2] NumPy. NumPy Documentation. https://numpy.org/doc/stable/ 

- [3] Rasterio. Rasterio Documentation. https://rasterio.readthedocs.io/en/stable/ 

- [4] Farshidi, S., Jansen, S., & Deldar, M. A Decision Model for Programming Language Ecosystem Selection: Seven Industry Case Studies. Information and Software Technology, 2021. https://www.sciencedirect.com/science/article/pii/ S0950584921001051 

- [5] GDAL. GDAL Documentation. https://gdal.org/en/stable/ 

Internal Project Sources: 

- [6] Habitat Maps for ODFW. Project Requirements Document. Fall 2026. https:// github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW/blob/main/docs/requirements.md 

- [7] Habitat Maps for ODFW. Project Design Document. Fall 2026. https://github.com/ kathryn-flinn-19/Habitat-Maps-for-ODFW/blob/main/docs/design.md 

- [8] Habitat Maps for ODFW. Starter Script. https://github.com/kathryn-flinn-19/HabitatMaps-for-ODFW/blob/main/starter_script/script.py 

- [9] Habitat Maps for ODFW. Team Charter. Fall 2026. https://docs.google.com/ document/d/1ra5AviUUtBaS4rGhQjW30E-4jT_ejfTbFMAynOHKBw0/edit 

