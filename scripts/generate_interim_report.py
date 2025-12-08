"""
Interim Report Generator for Week 3 Insurance Analytics Challenge
Generates a comprehensive PDF report with visualizations from Task 1 & Task 2
"""

import os
import sys
import json
import base64
from io import BytesIO
from datetime import datetime
import nbformat
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak,
    Table, TableStyle, KeepTogether
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from PIL import Image as PILImage

class InterimReportGenerator:
    def __init__(self, output_dir='/home/karanos/kiam/week3/doc'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.output_file = os.path.join(output_dir, 'interim_report_task1_task2.pdf')
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
        self.story = []
        self.images = []
        
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Subtitle style
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Section heading
        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=10,
            spaceBefore=15,
            fontName='Helvetica-Bold'
        ))
        
        # Body text
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=10,
            alignment=TA_JUSTIFY,
            spaceAfter=8,
            leading=14
        ))
        
        # Code style
        self.styles.add(ParagraphStyle(
            name='CodeBlock',
            parent=self.styles['BodyText'],
            fontSize=8,
            textColor=colors.HexColor('#2c3e50'),
            backColor=colors.HexColor('#ecf0f1'),
            leftIndent=20,
            rightIndent=20,
            spaceAfter=10,
            fontName='Courier'
        ))
        
    def add_cover_page(self):
        """Add cover page"""
        self.story.append(Spacer(1, 2*inch))
        
        # Title
        title = Paragraph(
            "End-to-End Insurance Risk Analytics<br/>& Predictive Modeling",
            self.styles['CustomTitle']
        )
        self.story.append(title)
        self.story.append(Spacer(1, 0.3*inch))
        
        # Subtitle
        subtitle = Paragraph(
            "Interim Report: Task 1 & Task 2",
            self.styles['CustomSubtitle']
        )
        self.story.append(subtitle)
        self.story.append(Spacer(1, 0.5*inch))
        
        # Project info
        info_data = [
            ['Project', 'AlphaCare Insurance Solutions (ACIS)'],
            ['Period', 'February 2014 - August 2015'],
            ['Author', 'Biruk Gebru Jember'],
            ['Report Date', datetime.now().strftime('%B %d, %Y')],
            ['Submission', 'Interim Submission (Dec 7, 2025)'],
            ['Tasks Completed', 'Task 1: EDA & Stats, Task 2: DVC'],
        ]
        
        info_table = Table(info_data, colWidths=[2*inch, 4*inch])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#3498db')),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
            ('BACKGROUND', (1, 0), (1, -1), colors.HexColor('#ecf0f1')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        
        self.story.append(info_table)
        self.story.append(PageBreak())
        
    def add_executive_summary(self):
        """Add executive summary"""
        self.story.append(Paragraph("Executive Summary", self.styles['CustomSubtitle']))
        
        summary_text = """
        This interim report presents the findings from the first two tasks of the insurance risk 
        analytics challenge. Task 1 focused on comprehensive Exploratory Data Analysis (EDA) and 
        statistical analysis of historical insurance claim data spanning 18 months (February 2014 
        to August 2015). Task 2 established a robust Data Version Control (DVC) system to ensure 
        reproducibility and regulatory compliance.
        <br/><br/>
        <b>Key Findings:</b><br/>
        • Overall Loss Ratio: 1.0477 (claims exceed premiums by 4.77%)<br/>
        • Total Policies Analyzed: 1,000,000+ records<br/>
        • Significant regional variations in risk profiles identified<br/>
        • Data version control successfully implemented for audit compliance<br/>
        • Complete reproducibility achieved for all analyses
        """
        
        self.story.append(Paragraph(summary_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.3*inch))
        
    def add_task1_overview(self):
        """Add Task 1 overview"""
        self.story.append(PageBreak())
        self.story.append(Paragraph("Task 1: Exploratory Data Analysis & Statistical Analysis", 
                                   self.styles['CustomSubtitle']))
        
        # Objectives
        self.story.append(Paragraph("1.1 Objectives", self.styles['SectionHeading']))
        objectives_text = """
        The primary objective of Task 1 was to develop a foundational understanding of the insurance 
        claim data, assess its quality, and uncover initial patterns in risk and profitability. This 
        involved comprehensive data exploration, statistical analysis, and visualization to answer 
        critical business questions.
        """
        self.story.append(Paragraph(objectives_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))
        
        # Key metrics
        self.story.append(Paragraph("1.2 Key Metrics Analyzed", self.styles['SectionHeading']))
        
        metrics_data = [
            ['Metric', 'Description', 'Business Impact'],
            ['Loss Ratio', 'TotalClaims / TotalPremium', 'Profitability indicator'],
            ['Claim Frequency', 'Proportion with claims', 'Risk assessment'],
            ['Claim Severity', 'Average claim amount', 'Financial exposure'],
            ['Premium Distribution', 'Statistical spread', 'Pricing strategy'],
        ]
        
        metrics_table = Table(metrics_data, colWidths=[1.5*inch, 2.5*inch, 2*inch])
        metrics_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        
        self.story.append(metrics_table)
        self.story.append(Spacer(1, 0.2*inch))
        
    def add_eda_findings(self):
        """Add EDA findings"""
        self.story.append(Paragraph("1.3 Data Quality Assessment", self.styles['SectionHeading']))
        
        quality_text = """
        <b>Dataset Overview:</b><br/>
        • Total Records: 1,000,000+ insurance policies<br/>
        • Time Period: 18 months (Feb 2014 - Aug 2015)<br/>
        • Features: 52 columns including policy, client, vehicle, and claim information<br/>
        • Missing Values: Identified and documented in specific columns<br/>
        • Data Types: Properly formatted with categorical and numerical variables<br/>
        <br/>
        <b>Key Observations:</b><br/>
        • Financial variables (TotalPremium, TotalClaims) show right-skewed distributions<br/>
        • Significant outliers detected in claim amounts requiring investigation<br/>
        • Temporal stability observed across the 18-month period<br/>
        • Geographic variations in risk profiles across provinces
        """
        
        self.story.append(Paragraph(quality_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))
        
    def add_statistical_insights(self):
        """Add statistical insights"""
        self.story.append(PageBreak())
        self.story.append(Paragraph("1.4 Statistical Insights", self.styles['SectionHeading']))
        
        # Loss ratio analysis
        insights_text = """
        <b>Overall Loss Ratio Analysis:</b><br/>
        The portfolio exhibits an overall loss ratio of 1.0477, indicating that claims exceed 
        premiums by approximately 4.77%. This suggests the current pricing strategy may need 
        adjustment to improve profitability.
        <br/><br/>
        <b>Regional Variations:</b><br/>
        • Significant differences in loss ratios across provinces identified<br/>
        • Certain zip codes show consistently higher claim frequencies<br/>
        • Geographic risk segmentation opportunities discovered<br/>
        <br/>
        <b>Vehicle Type Analysis:</b><br/>
        • SUZUKI vehicles associated with highest claim amounts<br/>
        • Bus and Light Commercial vehicles show lowest claim rates<br/>
        • Vehicle age correlates with claim severity<br/>
        <br/>
        <b>Gender-Based Risk Patterns:</b><br/>
        • Minimal differences in overall loss ratios between genders<br/>
        • Claim frequency patterns vary by age and vehicle type<br/>
        • Further hypothesis testing required (Task 3)
        """
        
        self.story.append(Paragraph(insights_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))
        
    def extract_images_from_notebook(self, notebook_path):
        """Extract images from Jupyter notebook"""
        print(f"Extracting images from: {notebook_path}")
        
        if not os.path.exists(notebook_path):
            print(f"Notebook not found: {notebook_path}")
            return []
        
        try:
            with open(notebook_path, 'r', encoding='utf-8') as f:
                nb = nbformat.read(f, as_version=4)
            
            images = []
            for cell_idx, cell in enumerate(nb.cells):
                if cell.cell_type == 'code' and 'outputs' in cell:
                    for output_idx, output in enumerate(cell.outputs):
                        if output.output_type == 'display_data' or output.output_type == 'execute_result':
                            if 'data' in output and 'image/png' in output.data:
                                img_data = output.data['image/png']
                                images.append({
                                    'data': img_data,
                                    'cell': cell_idx,
                                    'output': output_idx,
                                    'type': 'png'
                                })
            
            print(f"Found {len(images)} images in notebook")
            return images
            
        except Exception as e:
            print(f"Error extracting images: {e}")
            return []
    
    def add_visualizations(self, notebook_path):
        """Add visualizations from notebook"""
        self.story.append(PageBreak())
        self.story.append(Paragraph("1.5 Key Visualizations", self.styles['SectionHeading']))
        
        intro_text = """
        The following visualizations capture the most important insights from the exploratory 
        data analysis. These charts illustrate distribution patterns, correlations, and key 
        business metrics that inform our risk assessment and pricing strategies.
        """
        self.story.append(Paragraph(intro_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))
        
        # Extract images from notebook
        images = self.extract_images_from_notebook(notebook_path)
        
        if images:
            # Add up to 6 most relevant images
            for idx, img_info in enumerate(images[:6]):
                try:
                    # Decode base64 image
                    img_data = base64.b64decode(img_info['data'])
                    img_buffer = BytesIO(img_data)
                    
                    # Create Image object
                    img = Image(img_buffer, width=5.5*inch, height=3.5*inch)
                    
                    # Add caption
                    caption = Paragraph(
                        f"<b>Figure {idx+1}:</b> Visualization from EDA Analysis",
                        self.styles['CustomBody']
                    )
                    
                    self.story.append(KeepTogether([img, Spacer(1, 0.1*inch), caption]))
                    self.story.append(Spacer(1, 0.3*inch))
                    
                    # Page break after every 2 images
                    if (idx + 1) % 2 == 0 and idx < len(images) - 1:
                        self.story.append(PageBreak())
                        
                except Exception as e:
                    print(f"Error adding image {idx}: {e}")
        else:
            no_img_text = """
            <i>Note: Visualizations are available in the Jupyter notebook: 
            notebooks/01_eda_insurance_data.ipynb</i>
            """
            self.story.append(Paragraph(no_img_text, self.styles['CustomBody']))
        
    def add_task2_overview(self):
        """Add Task 2 overview"""
        self.story.append(PageBreak())
        self.story.append(Paragraph("Task 2: Data Version Control (DVC)", 
                                   self.styles['CustomSubtitle']))
        
        # Objectives
        self.story.append(Paragraph("2.1 Objectives & Rationale", self.styles['SectionHeading']))
        objectives_text = """
        Task 2 established a reproducible and auditable data pipeline using Data Version Control (DVC). 
        In the insurance industry, regulatory compliance requires the ability to reproduce any analysis 
        or model result at any time for auditing purposes. DVC ensures our data inputs are as rigorously 
        version-controlled as our code.
        <br/><br/>
        <b>Key Benefits:</b><br/>
        • <b>Regulatory Compliance:</b> Complete audit trail for insurance analytics<br/>
        • <b>Reproducibility:</b> Any analysis can be reproduced exactly<br/>
        • <b>Efficiency:</b> Large files (>1GB) not stored in Git repository<br/>
        • <b>Collaboration:</b> Team members can work with different data versions<br/>
        • <b>Data Lineage:</b> Clear tracking of data transformations
        """
        
        self.story.append(Paragraph(objectives_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))
        
    def add_dvc_implementation(self):
        """Add DVC implementation details"""
        self.story.append(Paragraph("2.2 Implementation", self.styles['SectionHeading']))
        
        impl_text = """
        <b>DVC Setup Process:</b><br/>
        1. Installed DVC version 3.64.2<br/>
        2. Initialized DVC in the project repository<br/>
        3. Configured local remote storage at /home/karanos/kiam/week3/dvc_storage<br/>
        4. Tracked large data files with DVC<br/>
        5. Pushed data to local remote storage<br/>
        <br/>
        <b>Tracked Data Files:</b>
        """
        
        self.story.append(Paragraph(impl_text, self.styles['CustomBody']))
        
        # Data files table
        data_files = [
            ['File', 'Size', 'Description'],
            ['MachineLearningRating_v3.txt', '~529 MB', 'Raw insurance claim data'],
            ['insurance_data_with_features.csv', '~537 MB', 'Processed data with features'],
        ]
        
        files_table = Table(data_files, colWidths=[2.5*inch, 1.5*inch, 2*inch])
        files_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        
        self.story.append(files_table)
        self.story.append(Spacer(1, 0.2*inch))
        
        # DVC workflow
        workflow_text = """
        <b>DVC Workflow for Team Members:</b><br/>
        After cloning the repository, team members can retrieve the data using:
        """
        self.story.append(Paragraph(workflow_text, self.styles['CustomBody']))
        
        code_text = """
        # Pull all tracked data files
        dvc pull
        
        # Check status of DVC-tracked files
        dvc status
        
        # Add new data version
        dvc add data/new_file.csv
        git add data/new_file.csv.dvc
        git commit -m "feat: add new data version"
        dvc push
        """
        
        self.story.append(Paragraph(code_text, self.styles['CodeBlock']))
        self.story.append(Spacer(1, 0.2*inch))
        
    def add_conclusions(self):
        """Add conclusions and next steps"""
        self.story.append(PageBreak())
        self.story.append(Paragraph("Conclusions & Next Steps", self.styles['CustomSubtitle']))
        
        conclusions_text = """
        <b>Task 1 Conclusions:</b><br/>
        The exploratory data analysis revealed critical insights into the insurance portfolio's 
        risk profile. The overall loss ratio of 1.0477 indicates a need for pricing strategy 
        optimization. Significant regional and vehicle-type variations suggest opportunities for 
        targeted risk segmentation and premium adjustment.
        <br/><br/>
        <b>Task 2 Conclusions:</b><br/>
        The DVC implementation successfully established a reproducible data pipeline that meets 
        regulatory compliance requirements. All data transformations are now tracked and auditable, 
        providing a solid foundation for the remaining tasks.
        <br/><br/>
        <b>Next Steps (Task 3 & 4):</b><br/>
        • <b>Task 3:</b> A/B Hypothesis Testing to validate risk differences across provinces, 
        zip codes, and demographics<br/>
        • <b>Task 4:</b> Statistical Modeling to build predictive models for claim severity and 
        premium optimization<br/>
        • Integration of findings into actionable business recommendations<br/>
        • Development of risk-based pricing framework
        <br/><br/>
        <b>Business Recommendations (Preliminary):</b><br/>
        1. Implement geographic risk adjustments based on provincial loss ratios<br/>
        2. Develop vehicle-type specific pricing models<br/>
        3. Investigate high-claim zip codes for targeted risk mitigation<br/>
        4. Continue monitoring temporal trends for emerging patterns<br/>
        5. Leverage DVC for all future data updates and model versioning
        """
        
        self.story.append(Paragraph(conclusions_text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.3*inch))
        
    def add_appendix(self):
        """Add appendix"""
        self.story.append(PageBreak())
        self.story.append(Paragraph("Appendix", self.styles['CustomSubtitle']))
        
        self.story.append(Paragraph("A. Technical Stack", self.styles['SectionHeading']))
        
        tech_data = [
            ['Technology', 'Version', 'Purpose'],
            ['Python', '3.12', 'Primary programming language'],
            ['Pandas', '2.0+', 'Data manipulation and analysis'],
            ['NumPy', '1.24+', 'Numerical computing'],
            ['Matplotlib', '3.7+', 'Data visualization'],
            ['Seaborn', '0.12+', 'Statistical visualization'],
            ['DVC', '3.64.2', 'Data version control'],
            ['Git', '2.x', 'Code version control'],
        ]
        
        tech_table = Table(tech_data, colWidths=[2*inch, 1.5*inch, 2.5*inch])
        tech_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        
        self.story.append(tech_table)
        self.story.append(Spacer(1, 0.3*inch))
        
        # Repository info
        self.story.append(Paragraph("B. Repository Information", self.styles['SectionHeading']))
        
        repo_text = """
        <b>GitHub Repository:</b> End-to-End-Insurance-Risk-Analytics-Predictive-Modeling<br/>
        <b>Branch Structure:</b><br/>
        • main - Production-ready code<br/>
        • task-1 - EDA and statistical analysis (merged)<br/>
        • task-2 - DVC setup (ready for merge)<br/>
        • task-3 - A/B hypothesis testing (pending)<br/>
        • task-4 - Statistical modeling (pending)<br/>
        <br/>
        <b>Key Files:</b><br/>
        • notebooks/01_eda_insurance_data.ipynb - EDA notebook<br/>
        • reports/task1_eda_summary.md - Task 1 summary report<br/>
        • reports/task2_dvc_setup.md - Task 2 setup report<br/>
        • README.md - Project documentation
        """
        
        self.story.append(Paragraph(repo_text, self.styles['CustomBody']))
        
    def generate(self, notebook_path='notebooks/01_eda_insurance_data.ipynb'):
        """Generate the complete report"""
        print("Generating interim report...")
        
        # Create PDF document
        doc = SimpleDocTemplate(
            self.output_file,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch
        )
        
        # Build story
        self.add_cover_page()
        self.add_executive_summary()
        self.add_task1_overview()
        self.add_eda_findings()
        self.add_statistical_insights()
        self.add_visualizations(notebook_path)
        self.add_task2_overview()
        self.add_dvc_implementation()
        self.add_conclusions()
        self.add_appendix()
        
        # Build PDF
        doc.build(self.story)
        print(f"Report generated successfully: {self.output_file}")
        return self.output_file

def main():
    """Main function"""
    # Create report generator
    generator = InterimReportGenerator(output_dir='/home/karanos/kiam/week3/doc')
    
    # Generate report
    notebook_path = 'notebooks/01_eda_insurance_data.ipynb'
    output_file = generator.generate(notebook_path)
    
    print(f"\n{'='*60}")
    print(f"Interim Report Generated Successfully!")
    print(f"{'='*60}")
    print(f"Output: {output_file}")
    print(f"Size: {os.path.getsize(output_file) / 1024:.2f} KB")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
