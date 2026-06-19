import importlib
import sys


REQUIRED_PACKAGES: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def get_package_version(package_name: str) -> str:
    try:
        metadata = importlib.import_module("importlib.metadata")
        version = getattr(metadata, "version")
        return str(version(package_name))
    except Exception:
        module = importlib.import_module(package_name)
        return str(getattr(module, "__version__", "unknown"))


def load_dependencies() -> dict[str, object]:
    loaded_modules: dict[str, object] = {}
    missing_packages: list[str] = []

    print("Checking dependencies:")
    for package_name, description in REQUIRED_PACKAGES.items():
        try:
            module = importlib.import_module(package_name)
            loaded_modules[package_name] = module
            version = get_package_version(package_name)
            print(f"[OK] {package_name} ({version}) - {description}")
        except ImportError:
            missing_packages.append(package_name)
            print(f"[MISSING] {package_name} - install required")

    if missing_packages:
        print()
        print("Some programs could not be loaded.")
        print("Install dependencies with pip:")
        print("pip install -r requirements.txt")
        print()
        print("Or install them with Poetry:")
        print("poetry install")
        sys.exit(1)

    return loaded_modules


def show_dependency_management_comparison() -> None:
    print()
    print("Dependency management comparison:")
    print("pip uses requirements.txt to install pinned packages directly.")
    print("Poetry uses pyproject.toml and a lock file")
    print("for reproducible projects.")
    print("Both approaches work best inside a virtual environment.")


def analyze_matrix_data(modules: dict[str, object]) -> None:
    pandas = modules["pandas"]
    numpy = modules["numpy"]
    pyplot = importlib.import_module("matplotlib.pyplot")

    print()
    print("Analyzing Matrix data...")
    random_generator = getattr(numpy, "random").default_rng(42)
    signal = random_generator.normal(loc=50.0, scale=12.0, size=1000)
    noise = random_generator.normal(loc=0.0, scale=4.0, size=1000)
    anomaly_score = getattr(numpy, "abs")(noise) + signal / 20.0

    dataframe_class = getattr(pandas, "DataFrame")
    dataframe = dataframe_class(
        {
            "signal_strength": signal,
            "noise": noise,
            "anomaly_score": anomaly_score,
        }
    )

    print(f"Processing {len(dataframe)} data points...")
    summary = dataframe.describe()
    print("Summary:")
    print(summary[["signal_strength", "anomaly_score"]])

    print("Generating visualization...")
    figure, axis = pyplot.subplots(figsize=(9, 5))
    axis.plot(dataframe.index, dataframe["signal_strength"], label="Signal")
    axis.plot(
        dataframe.index,
        dataframe["anomaly_score"],
        label="Anomaly score",
    )
    axis.set_title("Matrix Data Analysis")
    axis.set_xlabel("Data point")
    axis.set_ylabel("Value")
    axis.legend()
    axis.grid(True, alpha=0.3)
    figure.tight_layout()
    figure.savefig("matrix_analysis.png")
    pyplot.close(figure)

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    modules = load_dependencies()
    show_dependency_management_comparison()
    analyze_matrix_data(modules)


if __name__ == "__main__":
    main()
