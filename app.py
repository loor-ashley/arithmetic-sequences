import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The arithmetic sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The geometric sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence

def calculate_geometric_series_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric series using the mathematical formula.
    
    Args:
        first_term (float): The first term of the series
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms in the series
    
    Returns:
        float: The sum of the geometric series
    """
    if common_ratio == 1:
        # Special case: when r = 1, sum = n × a₁
        return num_terms * first_term
    else:
        # General formula: S_n = a₁ × (1 - r^n) / (1 - r)
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)

def main():
    # Set page title and header
    st.title("🔢 Mathematical Sequence Generator")
    st.markdown("Generate arithmetic or geometric sequences by specifying the parameters below.")
    
    # Sequence type selector
    st.header("Sequence Type")
    sequence_type = st.radio(
        "Choose sequence type:",
        ["Arithmetic", "Geometric"],
        index=0,
        help="Arithmetic: constant difference between terms | Geometric: constant ratio between terms"
    )
    
    # Create input section
    st.header("Input Parameters")
    
    # Create three columns for input fields
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=1.0,
            help=f"The first term of the {sequence_type.lower()} sequence"
        )
    
    with col2:
        if sequence_type == "Arithmetic":
            second_param = st.number_input(
                "Common Difference (d)",
                value=1.0,
                step=1.0,
                help="The constant difference between consecutive terms"
            )
        else:  # Geometric
            second_param = st.number_input(
                "Common Ratio (r)",
                value=2.0,
                step=0.1,
                help="The constant ratio between consecutive terms"
            )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="The number of terms to generate (must be positive)"
        )
    
    # Input validation
    if num_terms <= 0:
        st.error("⚠️ Number of terms must be a positive integer!")
        return
    
    if num_terms > 1000:
        st.warning("⚠️ For performance reasons, please limit the number of terms to 1000 or fewer.")
        return
    
    # Generate the sequence
    try:
        if sequence_type == "Arithmetic":
            sequence = generate_arithmetic_sequence(first_term, second_param, num_terms)
            formula_text = f"aₙ = {first_term} + (n-1) × {second_param}"
            param_name = "common difference"
        else:  # Geometric
            sequence = generate_geometric_sequence(first_term, second_param, num_terms)
            formula_text = f"aₙ = {first_term} × {second_param}^(n-1)"
            param_name = "common ratio"
        
        # Helper function for consistent number formatting
        def format_number(num):
            if isinstance(num, (int, float)):
                if float(num).is_integer():
                    return str(int(float(num)))
                else:
                    # Round to 6 decimal places to avoid long floats
                    return f"{num:.6g}"
            return str(num)
        
        # Display sequence information
        st.header(f"Generated {sequence_type} Sequence")
        
        # Show sequence formula
        st.markdown(f"**Formula:** {formula_text}")
        
        # Display sequence statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("First Term", f"{sequence[0]}")
        with col2:
            st.metric("Last Term", f"{sequence[-1]}")
        with col3:
            basic_sum = sum(sequence)
            st.metric("Sum of Terms", f"{basic_sum}")
        
        # Add geometric series sum calculation for geometric sequences
        if sequence_type == "Geometric":
            st.subheader("🧮 Geometric Series Sum")
            
            # Calculate using the proper geometric series formula
            formula_sum = calculate_geometric_series_sum(first_term, second_param, num_terms)
            
            # Display the formula and calculation
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("**Geometric Series Sum Formula:**")
                if second_param == 1:
                    st.markdown("When r = 1: S<sub>n</sub> = n × a₁", unsafe_allow_html=True)
                    st.markdown(f"S<sub>{num_terms}</sub> = {num_terms} × {format_number(first_term)}", unsafe_allow_html=True)
                else:
                    st.markdown("S<sub>n</sub> = a₁ × (1 - r<sup>n</sup>) / (1 - r)", unsafe_allow_html=True)
                    st.markdown(f"S<sub>{num_terms}</sub> = {format_number(first_term)} × (1 - {format_number(second_param)}<sup>{num_terms}</sup>) / (1 - {format_number(second_param)})", unsafe_allow_html=True)
                
                st.markdown(f"**S<sub>{num_terms}</sub> = {format_number(formula_sum)}**", unsafe_allow_html=True)
            
            with col2:
                st.markdown("**Verification:**")
                verification_diff = abs(basic_sum - formula_sum)
                if verification_diff < 1e-10:
                    st.success(f"✅ Formula sum matches calculated sum")
                else:
                    st.warning(f"⚠️ Small difference due to floating point precision: {verification_diff:.2e}")
                
                st.markdown(f"**Direct sum:** {format_number(basic_sum)}")
                st.markdown(f"**Formula sum:** {format_number(formula_sum)}")
        
        # Add nth term calculator
        st.subheader("🧮 Nth Term Calculator")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            n_position = st.number_input(
                "Find term at position (n)",
                min_value=1,
                max_value=1000000,  # Allow very large positions
                value=1,
                step=1,
                help="Enter any position to calculate the corresponding term value"
            )
        
        with col2:
            # Calculate the nth term using the appropriate sequence formula
            if sequence_type == "Arithmetic":
                nth_term = first_term + (n_position - 1) * second_param
            else:  # Geometric
                nth_term = first_term * (second_param ** (n_position - 1))
            
            # Display the calculation with clear steps
            st.markdown("**Calculation:**")
            if sequence_type == "Arithmetic":
                st.markdown(f"a<sub>{n_position}</sub> = {format_number(first_term)} + ({n_position} - 1) × {format_number(second_param)}", unsafe_allow_html=True)
                st.markdown(f"a<sub>{n_position}</sub> = {format_number(first_term)} + ({n_position - 1}) × {format_number(second_param)}", unsafe_allow_html=True)
                st.markdown(f"a<sub>{n_position}</sub> = {format_number(first_term)} + {format_number((n_position - 1) * second_param)}", unsafe_allow_html=True)
            else:  # Geometric
                st.markdown(f"a<sub>{n_position}</sub> = {format_number(first_term)} × {format_number(second_param)}<sup>{n_position - 1}</sup>", unsafe_allow_html=True)
                st.markdown(f"a<sub>{n_position}</sub> = {format_number(first_term)} × {format_number(second_param ** (n_position - 1))}", unsafe_allow_html=True)
            st.markdown(f"**a<sub>{n_position}</sub> = {format_number(nth_term)}**", unsafe_allow_html=True)
        
        # Add sequence visualization
        st.subheader("📊 Sequence Visualization")
        
        # Add toggle for visualization
        show_plot = st.checkbox("Show Visualization", value=True, help="Toggle to show/hide the sequence plot")
        
        if show_plot:
            # Create visualization only if sequence is not too large for performance
            if num_terms <= 500:
                import matplotlib.pyplot as plt
                
                # Create the plot
                fig, ax = plt.subplots(figsize=(10, 6))
                positions = list(range(1, num_terms + 1))
                
                # Plot the sequence as a line plot with markers
                ax.plot(positions, sequence, 'b-o', linewidth=2, markersize=4, alpha=0.7)
                
                # Customize the plot
                ax.set_xlabel('Position (n)', fontsize=12)
                ax.set_ylabel('Term Value (aₙ)', fontsize=12)
                ax.set_title(f'{sequence_type} Sequence: {formula_text}', fontsize=14)
                ax.grid(True, alpha=0.3)
                
                # Add some styling
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                
                # Display the plot in Streamlit with responsive width
                st.pyplot(fig, use_container_width=True)
                plt.close()  # Close to free memory
            else:
                st.info("📈 Visualization is disabled for sequences with more than 500 terms for performance reasons.")
        
        # Display the sequence
        st.subheader("Sequence Terms")
        
        # Format the sequence for display
        if num_terms <= 50:
            # For smaller sequences, display all terms in a nice format
            sequence_str = ", ".join([str(term) for term in sequence])
            st.markdown(f"**{sequence_str}**")
        else:
            # For larger sequences, show first 25 and last 25 terms
            first_25 = sequence[:25]
            last_25 = sequence[-25:]
            
            first_str = ", ".join([str(term) for term in first_25])
            last_str = ", ".join([str(term) for term in last_25])
            
            st.markdown(f"**First 25 terms:** {first_str}")
            st.markdown("**...**")
            st.markdown(f"**Last 25 terms:** {last_str}")
        
        # Export options
        st.subheader("📥 Export Options")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Option to copy the sequence
            if st.button("📋 Copy Sequence to Clipboard"):
                sequence_text = ", ".join([str(term) for term in sequence])
                st.code(sequence_text, language=None)
                st.success("Sequence copied! You can select and copy the text above.")
        
        with col2:
            # Option to download as CSV
            import csv
            import io
            
            # Create CSV data using built-in csv module (no pandas dependency)
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Write header
            writer.writerow(["Position", "Term_Value", "Calculation"])
            
            # Write data rows
            for i, term in enumerate(sequence, 1):
                if sequence_type == "Arithmetic":
                    calculation = f"{first_term} + ({i-1}) × {second_param} = {term}"
                else:  # Geometric
                    calculation = f"{first_term} × {second_param}^{i-1} = {term}"
                writer.writerow([i, term, calculation])
            
            # Get CSV string and encode with UTF-8 BOM for Excel compatibility
            csv_string = output.getvalue()
            csv_bytes = csv_string.encode('utf-8-sig')
            
            # Generate filename with cleaned parameters (remove .0 from integers)
            def clean_number(num):
                if float(num).is_integer():
                    return str(int(float(num)))
                return str(num)
            
            param_symbol = "d" if sequence_type == "Arithmetic" else "r"
            filename = f"{sequence_type.lower()}_sequence_a1_{clean_number(first_term)}_{param_symbol}_{clean_number(second_param)}_n_{clean_number(num_terms)}.csv"
            
            st.download_button(
                label="📁 Download as CSV",
                data=csv_bytes,
                file_name=filename,
                mime="text/csv",
                help="Download the sequence data as a CSV file"
            )
        
        # Display sequence as a table for better readability (optional)
        if st.checkbox("Show as Table"):
            # Create table data without pandas dependency
            table_data = []
            for i, term in enumerate(sequence, 1):
                if sequence_type == "Arithmetic":
                    calculation = f"{first_term} + ({i-1}) × {second_param} = {term}"
                else:  # Geometric
                    calculation = f"{first_term} × {second_param}^{i-1} = {term}"
                table_data.append({
                    "Position (n)": i,
                    "Term Value (aₙ)": term,
                    "Calculation": calculation
                })
            
            # Display using Streamlit's native dataframe support
            st.dataframe(table_data, use_container_width=True)
    
    except Exception as e:
        st.error(f"An error occurred while generating the sequence: {str(e)}")
    
    # Add information section
    with st.expander("ℹ️ About Mathematical Sequences"):
        st.markdown("""
        ## Arithmetic Sequences
        An **arithmetic sequence** is a sequence where the difference between consecutive terms is constant.
        
        **Formula:** aₙ = a₁ + (n-1)d
        
        **Examples:**
        - 2, 4, 6, 8, 10... (first term = 2, common difference = 2)
        - 10, 7, 4, 1, -2... (first term = 10, common difference = -3)
        
        ## Geometric Sequences
        A **geometric sequence** is a sequence where the ratio between consecutive terms is constant.
        
        **Formula:** aₙ = a₁ × r^(n-1)
        
        **Examples:**
        - 2, 4, 8, 16, 32... (first term = 2, common ratio = 2)
        - 100, 10, 1, 0.1, 0.01... (first term = 100, common ratio = 0.1)
        
        ## Key Terms:
        - **aₙ**: the nth term
        - **a₁**: the first term  
        - **d**: common difference (arithmetic)
        - **r**: common ratio (geometric)
        - **n**: position of the term
        """)

if __name__ == "__main__":
    main()
