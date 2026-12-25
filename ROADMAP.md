# Development Roadmap
## Overview

This document outlines the development direction, current progress, and planned milestones of the project.
The project aims to develop an open-source tool that applies adversarial perturbations to illustrations using machine learning models.
In addition to developing the software, the project aims to encourage collaboration between artists, developers, and researchers by making technical information and research findings accessible.

Note: This roadmap is a development plan, not a fixed commitment. Features, priorities, and implementation details may change as the project evolves.

## Current Status

Status: Early Development

The project is currently in its initial development stage.
The basic Python development environment has been established using uv, and a testing environment has been prepared using pytest.
Core functionality, including image processing, model loading, and adversarial perturbation generation, has not yet been implemented.

## Phase 0: Project Foundation

Status: In Progress

### Goals

Establish a maintainable development environment and prepare the project for open-source collaboration.

### Tasks
- [x] Set up the Python development environment using uv.
- [x] Configure basic testing with pytest.
- [x] Create and improve project documentation.
- [x] Select an open-source license.
- [ ] Decide this project name.
- [ ] Establish contribution guidelines.
- [ ] Configure automated testing using GitHub Actions.
- [ ] Define the initial software architecture.
### Completion Criteria
- Contributors can reproduce the development environment.
- Automated tests can be executed successfully.
- Basic project documentation is available.
- Contribution procedures are documented.

## Phase 1: Basic Image Processing

Status: Planned

## Goals

Implement the fundamental image processing functionality required for adversarial perturbation generation.

### Planned Tasks
- [ ] Implement image loading.
- [ ] Implement image saving.
- [ ] Support common image formats, starting with PNG.
- [ ] Implement basic image validation.
- [ ] Handle unsupported or corrupted image files.
- [ ] Add unit tests for image processing functions.
### Completion Criteria
- Supported images can be loaded and saved successfully.
- Image dimensions and color information are handled correctly.
- Invalid image inputs are handled appropriately.
- Image processing tests pass.

## Phase 2: Machine Learning Model Integration

Status: Planned

### Goals

Establish the infrastructure required to load and interact with machine learning models.

Planned Tasks
- [ ] Investigate suitable machine learning frameworks.
- [ ] Define a common model interface.
- [ ] Implement model loading.
- [ ] Implement basic model inference.
- [ ] Investigate gradient computation capabilities.
- [ ] Implement error handling for unsupported models.
- [ ] Add tests for model integration.
### Completion Criteria
- At least one supported model can be loaded.
- Basic inference can be performed.
- Model compatibility requirements are documented.
- Unsupported models produce understandable errors.
### Notes
Initial development will focus on a limited set of supported models.
Support for additional models will be considered after the basic architecture has been validated.

## Phase 3: Adversarial Perturbation Generation

Status: Planned

### Goals

Implement and evaluate an initial adversarial perturbation generation method.

### Planned Tasks
- [ ] Investigate existing adversarial machine learning research.
- [ ] Select an initial perturbation generation method.
- [ ] Implement the selected method.
- [ ] Integrate perturbation generation with supported models.
- [ ] Implement configurable perturbation parameters.
- [ ] Implement output image generation.
- [ ] Add automated tests.
### Completion Criteria
- Perturbations can be generated using a supported model.
- Generated images can be saved.
- Perturbation parameters can be configured.
- Basic functionality is covered by automated tests.
### Notes
The effectiveness of adversarial perturbations may vary depending on the target model and image processing conditions.
The project does not guarantee protection against all AI models or image processing methods.

## Phase 4: Evaluation and Research

Status: Planned

### Goals

Establish methods for evaluating perturbation effectiveness and image quality.

### Planned Tasks
- [ ] Define evaluation metrics.
- [ ] Implement basic image quality evaluation.
- [ ] Evaluate perturbation effects on supported models.
- [ ] Investigate the impact of image resizing and compression.
- [ ] Record experimental configurations.
- [ ] Publish reproducible experimental results.
- [ ] Document known limitations.
### Completion Criteria
- Evaluation procedures are documented.
- Experiments can be reproduced under documented conditions.
- Results can be compared across configurations.
- Known limitations are publicly documented.

## Phase 5: User Interface

Status: Planned

### Goals

Provide an accessible interface for users without programming experience.

### Planned Tasks
- [ ] Investigate suitable GUI frameworks.
- [ ] Design a basic user interface.
- [ ] Implement image selection.
- [ ] Implement model selection.
- [ ] Implement perturbation configuration.
- [ ] Implement image preview.
- [ ] Implement output image saving.
- [ ] Add Japanese, Chinese and English interface support.
- [ ] Improve error messages and user guidance.
### Completion Criteria
- Users can process images without using command-line commands.
- Basic operations are documented.
- Japanese, Chinese and English interfaces are available.
- Common errors are explained clearly.

## Phase 6: Distribution and Installation

Status: Planned

### Goals

Reduce installation complexity and make the application accessible to users without Python development experience.

### Planned Tasks
- [ ] Investigate Python application distribution methods.
- [ ] Implement basic environment checks.
- [ ] Develop a Windows installation or setup solution.
- [ ] Provide manual installation instructions for Linux.
- [ ] Provide manual installation instructions for macOS.
- [ ] Implement Japanese and English setup guidance.
- [ ] Provide links to detailed troubleshooting documentation.
- [ ] Test installation procedures on supported environments.
### Completion Criteria
- Windows users have a documented installation method.
- Linux and macOS users can access installation instructions.
- Setup procedures clearly explain their operations.
- Common installation problems are documented.
### Notes
The initial distribution strategy may differ between operating systems.
Automated setup support for additional platforms will be considered as development progresses.

## Phase 7: Website and Documentation

Status: Planned

### Goals

Create an accessible project website using GitHub Pages.
The website will provide information for both artists and developers.

### Planned Tasks
- [ ] Establish the GitHub Pages website.
- [ ] Create a project introduction page.
- [ ] Publish installation guides.
- [ ] Publish user documentation.
- [ ] Explain adversarial perturbation technology.
- [ ] Document technical limitations.
- [ ] Publish research findings.
- [ ] Provide Japanese and English documentation.
- [ ] Explain how users can contribute to the project.
### Completion Criteria
- The project website is publicly accessible.
- Users can find installation and usage instructions.
- Technical concepts are explained for non-technical audiences.
- Research information and limitations are accessible.

## Phase 8: Community Development

Status: Planned

### Goals

Encourage collaboration between artists, developers, and researchers.

### Planned Tasks
- [ ] Establish contribution guidelines.
- [ ] Prepare issue templates.
- [ ] Create channels for feature requests and feedback.
- [ ] Encourage non-code contributions.
- [ ] Document development decisions.
- [ ] Establish basic community guidelines.
- [ ] Improve accessibility of project discussions.
### Completion Criteria
- Contributors can understand how to participate.
- Artists can provide feedback without programming knowledge.
- Development discussions are accessible.
- Project decisions and development progress are documented.
## Future Considerations

The following features may be explored in future development.

These are not confirmed development commitments.

- Support for additional machine learning models.
- Multiple adversarial perturbation algorithms.
- Batch image processing.
- GPU acceleration improvements.
- Additional operating system support.
- Plugin-based model integration.
- Improved evaluation and benchmarking tools.
- Additional language support.
- Community-contributed research implementations.
## Development Principles

The project follows several guiding principles.

- Transparency
Development decisions, technical limitations, and research findings should be documented whenever possible.

- Accessibility
The software and its documentation should be accessible to users without advanced programming knowledge.

- Reproducibility
Research results should include sufficient information to support independent verification.

- Collaboration
Contributions from artists, developers, and researchers are encouraged.

- Incremental Development
The project prioritizes small, testable improvements over premature implementation of complex features.

- Tracking Development
Detailed development tasks and discussions will be managed through GitHub Issues.
This roadmap provides an overview of the project's direction and major development milestones.

For the latest development activity, please refer to the repository's Issues and Pull Requests.
