# Overview
This document describes the initial software architecture of the project.
The architecture is designed around three main principles:

- Simplicity: Keep the structure understandable and avoid unnecessary complexity.
- Modularity: Separate components according to their responsibilities.
- Extensibility: Allow new functionality to be introduced without requiring major changes to existing components.

The architecture described here represents the current design direction and may evolve as development progresses.

# Architecture
The application consists of several independent components.
```
        CLI              GUI
         |                |
         +--------+-------+
                  |
                  v
           Configuration
                  |
                  v
           PipelineConfig
                  |
                  v
              Pipeline
                  |
         +--------+--------+
         |        |        |
         v        v        v
       Input   Processing Output
         |        |        |
       Image  Perturbation Image
       Model     Engine    Writer
 
```
The CLI and GUI provide different ways for users to configure and execute the application.
Both interfaces ultimately produce a common configuration object that is passed to the Pipeline.
The Pipeline coordinates the processing components without depending on the user interface.

# Components
## 1. User Interfaces
The application may provide multiple user interfaces.
Initially, development will focus on a command-line interface.
A graphical user interface may be introduced later.

## CLI

The CLI is responsible for:
- Accepting command-line arguments.
- Providing command-line interaction.
- Displaying results and error messages.
- Passing user-provided values to the configuration component.

### GUI
The GUI is responsible for:
- Providing graphical controls.
- Accepting user input.
- Allowing users to configure processing options.
- Displaying progress and results.
- Passing user-provided values to the configuration component.

Neither interface should implement image processing or model execution logic.

## 2. Configuration

The Configuration component converts user-provided values into a common configuration object.
Its responsibilities include:
- Converting input values into appropriate data types.
- Validating configuration values.
- Applying default values when appropriate.
- Creating a PipelineConfig object.

Configuration values may originate from:
- Command-line arguments.
- Graphical user interface controls.
- Configuration files.
The Pipeline does not directly parse these input sources.

## 3. PipelineConfig
PipelineConfig is the common configuration object used by the Pipeline.
It contains the information required to execute a processing operation.
An initial implementation may resemble:
```
from dataclasses import dataclass
from pathlib import Path
 
@dataclass
class PipelineConfig:
    image_path: Path
    model_path: Path
    output_path: Path
    processor: str
```
The configuration structure may be extended as additional processing capabilities are introduced.

## 4. Pipeline
The Pipeline is responsible for coordinating the application's processing workflow.
Its responsibilities include:
- Receiving a PipelineConfig object.
- Selecting appropriate processing components.
- Coordinating execution order.
- Passing data between components.
- Handling or propagating processing errors.
- Returning processing results.
The Pipeline must remain independent of CLI and GUI implementations.
It should not directly:
- Parse command-line arguments.
- Read user interface controls.
- Parse configuration files.
- Request interactive user input.
## 5. Input
The Input component is responsible for loading resources required for processing.
Initially, these resources include:
- Image files.
- Machine learning models.
The Input component may be extended to support additional image formats and model types.
Whenever practical, input implementations should convert resources into common internal representations.
This reduces dependencies between input formats and processing algorithms.

## 6. Processing
The Processing component performs operations on images using supported machine learning models.
Its responsibilities may include:
- Executing adversarial perturbation algorithms.
- Applying processing parameters.
- Producing processed image data.
- Reporting processing errors.
Different processing algorithms may be implemented as separate modules.
The Processing component should not depend on CLI or GUI implementations.

## 7. Output
The Output component is responsible for exporting processing results.
Its responsibilities include:
- Saving processed images.
- Supporting output formats.
- Handling output-related errors.
Additional output formats may be introduced without changing the user interface or processing algorithms.

# Processing Workflow

A typical execution follows these steps:
- The user provides configuration values through the CLI or GUI.
- The Configuration component validates the values.
- A PipelineConfig object is created.
- The Pipeline receives the configuration object.
- The Pipeline selects the required components.
- The Input component loads the image and model.
- The Processing component performs the requested operation.
- The Output component saves the result.
- The Pipeline returns the execution result to the calling interface.

# Extensibility
The architecture should allow new functionality to be added while minimizing changes to existing components.
Examples include:
## Additional Image Formats
New image formats may be supported by extending the Input and Output components.
Processing algorithms should not need to understand the original image file format.

## Additional Models
New model implementations may be introduced through the Input component.
Model-specific requirements should be handled by the corresponding model implementation.

## Additional Processing Algorithms
New processing methods may be introduced as independent modules within the Processing component.
The Pipeline selects the appropriate implementation according to the configuration.

## Additional User Interfaces
New user interfaces may be introduced without changing the Pipeline.
Each interface only needs to provide configuration values that can be converted into PipelineConfig.

# Design Guidelines
Contributors should follow these guidelines when modifying the architecture.

## Keep Components Focused
Each component should have a clearly defined responsibility.
Avoid introducing unrelated functionality into existing components.

## Prefer Simple Implementations
Do not introduce complex abstraction layers or plugin systems unless they solve a demonstrated problem.
Maintain Interface Independence
Core processing functionality must not depend on the CLI or GUI.

## Preserve Testability
Components should be designed so they can be tested independently whenever practical.
Document Significant Changes
Significant architectural changes should be discussed and documented.

## Future Considerations
The following topics remain open for future design decisions:
- Internal image representation.
- Machine learning model interfaces.
- Processing algorithm interfaces.
- Configuration file format.
- Error handling conventions.
- Progress reporting.
- Cancellation support.
- Asynchronous execution.
- Plugin systems.
These decisions will be made incrementally as implementation requirements become clearer.

# Architecture Status
Status: Initial Design
This architecture is intended to guide early development.
It is not considered final and may be revised based on implementation experience, testing, and community feedback.
