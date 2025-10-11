import streamlit as st
import pandas as pd
import altair as alt

def main():
    st.title("📊 Interactive Data Plotter")

    uploaded_file = st.file_uploader("Drag and drop your file here", type=["csv", "xlsx"])

    @st.cache_data
    def load_df(uploaded_file):
        if uploaded_file is not None:
            if uploaded_file.name.endswith(".csv"):
                return pd.read_csv(uploaded_file)
            elif uploaded_file.name.endswith(".xlsx"):
                return pd.read_excel(uploaded_file)
        return None

    df = load_df(uploaded_file)

    if df is not None:
        st.success("✅ File loaded successfully!")

        # Column selectors
        cols = df.columns.tolist()
        x_col = st.selectbox("Choose X-axis:", cols, index=0)
        y_col = st.selectbox("Choose Y-axis:", cols, index=min(1, len(cols)-1))
        group_col = st.selectbox("Group by (optional):", ["None"] + cols)

        # Plot options
        plot_type = st.selectbox("Choose plot type:", ["Bar Plot", "Dot Plot", "Stacked Bar Plot"])
        point_size = st.slider("Dot size", 10, 300, 100, step=10)
        point_opacity = st.slider("Dot opacity", 0.0, 1.0, 0.8, step=0.1)

        # Define functions
        def bar_with_points(df, x_col, y_col, group=None):
            if group and group != "None":
                # Bars at mean
                bars = (
                    alt.Chart(df)
                    .mark_bar()
                    .encode(
                        x=alt.X(f"{group}:N", title=group),
                        y=alt.Y(f"mean({y_col}):Q", title=f"Mean {y_col}"),
                        color=alt.Color(f"{group}:N", scale=alt.Scale(scheme='tableau10'),
                                        legend=alt.Legend(title=group, symbolStrokeWidth=0.8))
                    )
                )

                # Error bars = standard deviation
                errorbars = (
                    alt.Chart(df)
                    .mark_errorbar(ticks=True, color="black", size=15, thickness=0.8)
                    .encode(
                        x=alt.X(f"{group}:N"),
                        y=alt.Y(f"{y_col}:Q",
                                aggregate='stdev',  # <--- standard deviation
                                title=f"Standard deviation of {y_col}")
                    )
                )

                # Optional points
                points = (
                    alt.Chart(df)
                    .mark_circle(size=point_size, opacity=point_opacity, stroke="black", strokeWidth=0.8)
                    .encode(
                        x=alt.X(f"{group}:N"),
                        y=alt.Y(f"{y_col}:Q"),
                        color=alt.Color(f"{group}:N", legend=None),
                        tooltip=df.columns.tolist()
                    )
                )

                return bars + errorbars + points
            else:
                # No group
                return (
                    alt.Chart(df)
                    .mark_bar(color="steelblue")
                    .encode(
                        x=alt.X(f"{x_col}:N", title=x_col),
                        y=alt.Y(f"{y_col}:Q", title=f"{y_col}"),
                        tooltip=df.columns.tolist()
                    )
                )

        def dotplot(df, x_col, y_col, group=None):
            if group is not None and group != "None" and group in df.columns:
                if pd.api.types.is_numeric_dtype(df[group]):
                    color_encoding=alt.Color(f"{group}:Q", scale=alt.Scale(scheme='viridis'))
                    size_encoding=alt.Size(f"{group}:Q", legend=alt.Legend(title=group, symbolStrokeWidth=0.8))

                    encodings = {  "x" : alt.X(f"{x_col}:N", title=x_col),
                                "y" : alt.Y(f"{y_col}:Q", title=y_col),
                                "fill" : color_encoding,
                                "size" : size_encoding,
                                "tooltip" : df.columns.tolist() }
                else:
                    color_encoding=alt.Color(f"{group}:N", scale=alt.Scale(scheme='tableau10'))
                    shape_encoding=alt.Shape(f"{group}:N", legend=alt.Legend(title=group, symbolStrokeWidth=0.8))

                    encodings = {  "x" : alt.X(f"{x_col}:N", title=x_col),
                                "y" : alt.Y(f"{y_col}:Q", title=y_col),
                                "fill" : color_encoding,
                                "shape" : shape_encoding,
                                "tooltip" : df.columns.tolist() }
                return (
                    alt.Chart(df)
                    .mark_point(size=point_size, opacity=point_opacity, stroke="black",strokeWidth=0.8)
                    .encode(**encodings)
                )
            else:
                return (
                    alt.Chart(df)
                    .mark_circle(size=point_size, opacity=point_opacity, color="black", strokeWidth=0.8)
                    .encode(
                        x=alt.X(f"{x_col}:N", title=x_col),
                        y=alt.Y(f"{y_col}:Q", title=y_col),
                        tooltip=df.columns.tolist()
                    )
                )


        def stacked_bar_plots(df, x_col, y_col, group=None):
                if group and group != "None" and group != x_col:
                    bars = (
                        alt.Chart(df)
                        .mark_bar()
                        .encode(
                            x=alt.X(f"{x_col}:N", title=x_col),
                            y=alt.Y(f"sum({y_col}):Q", stack='normalize', title=f"Sum of {y_col}"),
                            color=alt.Color(f"{group}:N", scale=alt.Scale(scheme='tableau10'), legend=alt.Legend(title=group, symbolStrokeWidth=0.8))
                        )
                    )
                    points = (
                        alt.Chart(df)
                        .mark_circle(size=point_size, opacity=point_opacity, stroke="black", strokeWidth=0.8)
                        .encode(
                            x=alt.X(f"{x_col}:N", title=x_col),
                            y=alt.Y(f"{y_col}:Q", stack='normalize', title=y_col),
                            color=alt.Color(f"{group}:N", scale=alt.Scale(scheme='tableau10'), legend=alt.Legend(title=group, symbolStrokeWidth=0.8)),
                            tooltip=df.columns.tolist()
                        )
                    )
                    return bars + points
                else:
                    st.info("Choose a group column or a group column differing from x_col for stacked bar plots")

        # Switch between plot types
        if plot_type == "Bar Plot":
            chart = bar_with_points(df, x_col, y_col, group_col)
        elif plot_type == "Dot Plot":
            chart = dotplot(df, x_col, y_col, group_col)
        elif plot_type == "Stacked Bar Plot":
            chart = stacked_bar_plots(df, x_col, y_col, group_col)
        else:
            chart = None

        if chart is not None:
            st.altair_chart(chart.interactive(), use_container_width=True)
    else:
        st.info("Please upload a CSV or XLSX file to begin.")

if __name__ == "__main__":
    main()
