
# Project 8: Software Package Installation
# and Dependency Management System

class PackageManager:

    def __init__(self, capacity):
        self.capacity = capacity

        # Package database
        self.packages = {
            'A': {'version': '1.0', 'size': 120, 'deps': ['B', 'C']},
            'B': {'version': '1.0', 'size': 80, 'deps': ['D']},
            'C': {'version': '1.0', 'size': 60, 'deps': ['D', 'E']},
            'D': {'version': '1.0', 'size': 40, 'deps': []},
            'E': {'version': '1.0', 'size': 30, 'deps': []},
            'F': {'version': '1.0', 'size': 100, 'deps': ['B', 'E']}
        }

        self.installed = set()
        self.explicit = set()
        self.automatic = set()

    # Find dependencies and detect circular dependencies
    def get_order(self, package):
        visited = set()
        visiting = set()
        order = []

        def dfs(pkg):
            if pkg not in self.packages:
                raise ValueError("Package not found: " + pkg)

            if pkg in visiting:
                raise ValueError("Circular dependency detected!")

            if pkg in visited:
                return

            visiting.add(pkg)

            for dep in self.packages[pkg]['deps']:
                dfs(dep)

            visiting.remove(pkg)
            visited.add(pkg)
            order.append(pkg)

        dfs(package)
        return order

    # Install a package
    def install(self, package):

        try:
            order = self.get_order(package)
        except ValueError as error:
            print("Installation failed:", error)
            return

        required = [p for p in order if p != package]
        new_packages = [p for p in order
                        if p not in self.installed]

        total_size = sum(
            self.packages[p]['size'] for p in new_packages
        )

        print("\nRequired dependencies:", required)
        print("Installation sequence:", order)
        print("Total storage required:", total_size, "MB")

        # Check available storage
        used = sum(
            self.packages[p]['size'] for p in self.installed
        )

        if used + total_size > self.capacity:
            print("Installation cancelled!")
            print("Insufficient storage space.")
            return

        # Install packages
        for p in new_packages:
            self.installed.add(p)

            if p != package:
                self.automatic.add(p)

            print("Installed:", p)

        # Mark requested package as explicitly installed
        self.explicit.add(package)
        self.automatic.discard(package)

        if not new_packages:
            print("Package already installed. No reinstallation.")

        print("\nInstalled packages:", sorted(self.installed))

    # Find all packages needed by explicit installations
    def required_packages(self):
        required = set()

        def visit(pkg):
            if pkg in required:
                return

            required.add(pkg)

            for dep in self.packages[pkg]['deps']:
                visit(dep)

        for pkg in self.explicit:
            visit(pkg)

        return required

    # Remove a package safely
    def remove(self, package):

        if package not in self.installed:
            print("\nPackage is not installed:", package)
            return

        # Check whether another installed package needs it
        dependents = [
            p for p in self.installed
            if p != package and
            package in self.packages[p]['deps']
        ]

        if dependents:
            print("\nRemoval blocked!")
            print(package, "is required by:", dependents)
            return

        self.installed.remove(package)
        self.explicit.discard(package)
        self.automatic.discard(package)

        print("\nRemoved package:", package)

        # Find automatically installed packages
        # that are no longer needed
        needed = self.required_packages()

        unused = self.automatic - needed

        for p in sorted(unused):
            self.installed.remove(p)
            self.automatic.remove(p)
            print("Removed unused dependency:", p)

        print("Unused dependencies:", sorted(unused))
        print("Installed packages:", sorted(self.installed))


# Main program
if __name__ == "__main__":

    manager = PackageManager(500)

    print("SOFTWARE PACKAGE MANAGEMENT SYSTEM")
    print("Available packages: A, B, C, D, E, F")

    package = input("\nEnter package to install: ").upper()

    manager.install(package)

    choice = input("\nEnter package to remove (or N): ").upper()

    if choice != 'N':
        manager.remove(choice)

    print("\nFinal installed packages:",
          sorted(manager.installed))

    print("Program completed successfully.")
